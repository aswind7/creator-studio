from __future__ import annotations

import json
import math
import wave
from pathlib import Path
from typing import Any

from .models import read_jsonl


def wav_data(path: Path) -> tuple[wave._wave_params, bytes]:
    with wave.open(str(path), "rb") as source:
        params = source.getparams()
        pcm = source.readframes(params.nframes)
    if params.nframes <= 0 or not any(pcm):
        raise ValueError(f"音频为空或静音：{path}")
    if (params.nchannels, params.sampwidth) != (1, 2):
        raise ValueError(f"当前离线音轨要求单声道 PCM16 WAV：{path}")
    return params, pcm


def stamp(seconds: float) -> str:
    millis = max(0, round(seconds * 1000))
    hours, millis = divmod(millis, 3_600_000)
    minutes, millis = divmod(millis, 60_000)
    secs, millis = divmod(millis, 1000)
    return f"{hours:02}:{minutes:02}:{secs:02},{millis:03}"


def build_audio_timeline(episode: Path) -> dict[str, Any]:
    episode = episode.resolve()
    config = json.loads((episode / "episode.json").read_text(encoding="utf-8"))
    lines, errors = read_jsonl(episode / "剧本/完整逐句台词.jsonl")
    if errors:
        raise ValueError("\n".join(x["message"] for x in errors))
    inventory, errors = read_jsonl(episode / "素材/清单.jsonl")
    if errors:
        raise ValueError("\n".join(x["message"] for x in errors))
    by_id = {item.get("id"): item for item in inventory}
    audio = config.get("audio", {})
    rate = int(audio.get("sample_rate", 22050))
    gap_samples = round(rate * int(audio.get("gap_ms", 300)) / 1000)
    tail_samples = round(rate * int(audio.get("tail_ms", 1000)) / 1000)
    if rate <= 0 or gap_samples < 0 or tail_samples < 0:
        raise ValueError("音频采样率、句间隔和尾静音设置无效")

    entries, caption_events, pcm_parts = [], [], []
    cursor = 0
    reference_params = None
    for line in lines:
        asset_id = line.get("audio_asset")
        if not asset_id or asset_id not in by_id:
            raise ValueError(f"台词 {line.get('id')} 尚未绑定有效的逐句音频素材")
        asset = by_id[asset_id]
        if asset.get("type") != "audio" or not asset.get("path"):
            raise ValueError(f"素材 {asset_id} 不是已登记的音频文件")
        source = (episode / asset["path"]).resolve()
        try:
            source.relative_to(episode)
        except ValueError as exc:
            raise ValueError(f"音频路径越出本期目录：{asset_id}") from exc
        params, pcm = wav_data(source)
        if params.framerate != rate:
            raise ValueError(f"音频采样率 {params.framerate} 与工程要求 {rate} 不符：{asset_id}")
        if reference_params is None:
            reference_params = params
        elif (params.framerate, params.nchannels, params.sampwidth, params.comptype) != (
            reference_params.framerate, reference_params.nchannels, reference_params.sampwidth, reference_params.comptype
        ):
            raise ValueError(f"逐句 WAV 格式不一致：{asset_id}")
        count = len(pcm) // params.sampwidth
        start, end = cursor, cursor + count
        start_s, end_s = start / rate, end / rate
        entries.append({"id": line["id"], "speaker": line["speaker"], "text": line["text"],
                        "start_sample": start, "end_sample": end, "start": start_s, "end": end_s,
                        "duration": count / rate, "audio_asset": asset_id})
        chunks = line["caption_segments"]
        weights = [max(1, len(chunk.strip())) for chunk in chunks]
        total_weight = sum(weights)
        cap_cursor = start
        for index, (chunk, weight) in enumerate(zip(chunks, weights)):
            cap_end = end if index == len(chunks) - 1 else start + round(count * sum(weights[:index + 1]) / total_weight)
            caption_events.append({"line_id": line["id"], "text": chunk, "start_sample": cap_cursor,
                                   "end_sample": cap_end, "start": cap_cursor / rate, "end": cap_end / rate,
                                   "timing": "estimated"})
            cap_cursor = cap_end
        pcm_parts.append(pcm)
        cursor = end
        if line is not lines[-1]:
            pcm_parts.append(b"\0" * (gap_samples * params.sampwidth))
            cursor += gap_samples
    if reference_params is None:
        raise ValueError("台词列表为空")
    pcm_parts.append(b"\0" * (tail_samples * reference_params.sampwidth))
    total_samples = cursor + tail_samples
    target = episode / "配音/成片音轨/all.wav"
    target.parent.mkdir(parents=True, exist_ok=True)
    temp = target.with_suffix(".partial.wav")
    with wave.open(str(temp), "wb") as output:
        output.setnchannels(1)
        output.setsampwidth(2)
        output.setframerate(rate)
        output.writeframes(b"".join(pcm_parts))
    temp.replace(target)

    subtitle_path = episode / "配音/成片音轨/subtitles.srt"
    subtitle_path.write_text("\n\n".join(f"{i}\n{stamp(c['start'])} --> {stamp(c['end'])}\n{c['text']}" for i, c in enumerate(caption_events, 1)) + "\n", encoding="utf-8")
    fps = int(config["video"]["fps"])
    total_frames = math.ceil(total_samples * fps / rate)
    timeline = {"schema_version": 1, "fps": fps, "sample_rate": rate, "total_samples": total_samples,
                "total_frames": total_frames, "duration": total_samples / rate, "utterances": entries,
                "captions": caption_events, "shots": [], "chapters": []}
    (episode / "timeline.json").write_text(json.dumps(timeline, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    with (episode / "配音/成片音轨/manifest.jsonl").open("w", encoding="utf-8") as output:
        for entry in entries:
            output.write(json.dumps(entry, ensure_ascii=False) + "\n")
    return timeline
