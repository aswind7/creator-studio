from __future__ import annotations

import json
import hashlib
import shutil
from pathlib import Path

FOLDERS = ("剧本", "素材/角色PNG", "素材/录音", "素材/背景视频", "素材/音乐", "配音/原始", "配音/处理版", "配音/成片音轨", "样片", "成片", "记录/任务", "记录/快照")


def create_demo(destination: Path) -> None:
    destination = destination.expanduser().resolve()
    if destination.exists() and any(destination.iterdir()):
        raise FileExistsError(f"目标目录不是空目录：{destination}")
    destination.mkdir(parents=True, exist_ok=True)
    for name in FOLDERS:
        (destination / name).mkdir(parents=True, exist_ok=True)
    config = {
        "schema_version": 1, "episode_id": "demo-001", "revision": 1,
        "title": "下班后为什么还在等消息", "audience": "下班后仍在等工作消息的人",
        "template": "dialogue_landscape", "duration_mode": "audio", "target_seconds": 10,
        "video": {"width": 1280, "height": 720, "fps": 30, "background_start": 10},
        "audio": {"sample_rate": 22050, "gap_ms": 300, "tail_ms": 1000, "provider": "import"},
        "cast": [
            {"name": "孙悟空", "pack": "wk", "voice": None, "speed": 1.0, "glow": "#FF3028", "x": 0.2, "top": 0.48},
            {"name": "猪八戒", "pack": "bj", "voice": None, "speed": 1.1, "glow": "#FFD652", "x": 0.8, "top": 0.45}],
        "music": None, "subtitle": {"font": "zh_bold", "size": 84, "stroke": 7, "center_y": 0.86, "margin_x": 48},
        "cover": {"lines": ["明明下班了", "还在等谁的消息？"], "ratios": ["16:9", "4:3"]},
        "platforms": ["B站", "抖音", "小红书"]}
    lines = [
        {"id": "L001", "section": "hook", "speaker": "猪八戒", "text": "猴哥，手机没响，我怎么还在等？", "emo_text": "自嘲，前半句轻，最后带困惑", "emo_weight": 0.7, "pose": "talk", "listener_pose": "think", "caption_segments": ["猴哥，手机没响，", "我怎么还在等？"], "kind": "example", "source_ids": [], "audio_asset": None},
        {"id": "L002", "section": "discussion", "speaker": "孙悟空", "text": "你等的是消息，还是一句可以下班了？", "emo_text": "先确认，再放慢追问", "emo_weight": 0.58, "pose": "talk", "listener_pose": "idle", "caption_segments": ["你等的是消息，", "还是一句可以下班了？"], "kind": "opinion", "source_ids": [], "audio_asset": None}]
    (destination / "episode.json").write_text(json.dumps(config, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (destination / "剧本/完整逐句台词.jsonl").write_text("".join(json.dumps(x, ensure_ascii=False) + "\n" for x in lines), encoding="utf-8")
    sample = Path(__file__).resolve().parents[1] / "examples/media/孙悟空猪八戒-Minecraft跑酷演示.mp4"
    sample_rel = "素材/背景视频/孙悟空猪八戒-Minecraft跑酷演示.mp4"
    sample_sha = None
    if sample.is_file():
        shutil.copy2(sample, destination / sample_rel)
        digest = hashlib.sha256((destination / sample_rel).read_bytes()).hexdigest()
        sample_sha = digest
    asset = {"id": "sample-video", "type": "video", "path": sample_rel if sample_sha else "", "origin": "GameplaysForFree / 项目示例成片", "source_url": "https://www.youtube.com/watch?v=3m6zubSVaeg", "license_url": "https://creativecommons.org/licenses/by/4.0/", "rights": "licensed" if sample_sha else "unknown", "sha256": sample_sha, "note": "Minecraft 跑酷背景按 CC BY 4.0 署名；发布前核对整段混剪中其他元素的权利"}
    (destination / "素材/清单.jsonl").write_text(json.dumps(asset, ensure_ascii=False) + "\n", encoding="utf-8")
    (destination / "README.md").write_text("# 下班后为什么还在等消息\n\n这是一个可编辑的练习工程，包含孙悟空与猪八戒样片视频用于观看。样片已导入本期背景素材目录。人物逐句 PNG 与分轨配音尚未添加，不能用这一条混剪视频拆解成可编辑工程。发布前请核对样片内所有元素的使用范围。\n\n背景片源和署名要求见 `素材/清单.jsonl`。\n", encoding="utf-8")
