from __future__ import annotations

import json
from pathlib import Path
from typing import Any

REQUIRED_DIRS = ("剧本", "素材", "配音", "样片", "成片", "记录")


def read_jsonl(path: Path) -> tuple[list[dict[str, Any]], list[dict[str, str]]]:
    rows, errors = [], []
    if not path.is_file():
        return rows, [{"file": str(path), "location": "-", "message": "文件不存在"}]
    for number, raw in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not raw.strip():
            continue
        try:
            value = json.loads(raw)
            if not isinstance(value, dict):
                raise ValueError("每行必须是 JSON 对象")
            rows.append(value)
        except (json.JSONDecodeError, ValueError) as exc:
            errors.append({"file": str(path), "location": f"第 {number} 行", "message": str(exc)})
    return rows, errors


def validate_episode(directory: Path) -> list[dict[str, str]]:
    errors: list[dict[str, str]] = []
    config_path = directory / "episode.json"
    try:
        config = json.loads(config_path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return [{"file": "episode.json", "location": "-", "message": "工程配置不存在"}]
    except json.JSONDecodeError as exc:
        return [{"file": "episode.json", "location": f"第 {exc.lineno} 行", "message": exc.msg}]
    for key in ("schema_version", "episode_id", "title", "template", "video", "cast"):
        if key not in config:
            errors.append({"file": "episode.json", "location": key, "message": "必填字段缺失"})
    if config.get("schema_version") != 1:
        errors.append({"file": "episode.json", "location": "schema_version", "message": "当前只支持版本 1"})
    video = config.get("video", {})
    for key in ("width", "height", "fps"):
        if not isinstance(video.get(key), int) or video.get(key, 0) <= 0:
            errors.append({"file": "episode.json", "location": f"video.{key}", "message": "必须为正整数"})
    if video.get("width", 0) % 2 or video.get("height", 0) % 2:
        errors.append({"file": "episode.json", "location": "video", "message": "视频宽高必须为偶数"})
    for folder in REQUIRED_DIRS:
        if not (directory / folder).is_dir():
            errors.append({"file": folder, "location": "-", "message": "工程目录缺失"})
    dialogue, parse_errors = read_jsonl(directory / "剧本/完整逐句台词.jsonl")
    errors.extend(parse_errors)
    seen: set[str] = set()
    speakers = {entry.get("name") for entry in config.get("cast", [])}
    for index, line in enumerate(dialogue, 1):
        location = f"第 {index} 行"
        line_id = line.get("id")
        if not isinstance(line_id, str) or not line_id.strip():
            errors.append({"file": "完整逐句台词.jsonl", "location": location, "message": "id 必须是非空字符串"})
        elif line_id in seen:
            errors.append({"file": "完整逐句台词.jsonl", "location": line_id, "message": "ID 重复"})
        else:
            seen.add(line_id)
        if not isinstance(line.get("text"), str) or not line["text"].strip():
            errors.append({"file": "完整逐句台词.jsonl", "location": location, "message": "text 必须有内容"})
        if line.get("speaker") not in speakers:
            errors.append({"file": "完整逐句台词.jsonl", "location": line_id or location, "message": "speaker 不在角色表中"})
        captions = line.get("caption_segments", [])
        if not isinstance(captions, list) or not captions or not all(isinstance(x, str) and x.strip() for x in captions):
            errors.append({"file": "完整逐句台词.jsonl", "location": line_id or location, "message": "caption_segments 必须是非空字符串数组"})
        elif "".join(captions) != line.get("text"):
            errors.append({"file": "完整逐句台词.jsonl", "location": line_id or location, "message": "字幕分段拼接后必须等于口播文本"})
        weight = line.get("emo_weight", 0.7)
        if not isinstance(weight, (float, int)) or not 0 <= weight <= 1:
            errors.append({"file": "完整逐句台词.jsonl", "location": line_id or location, "message": "emo_weight 必须在 0 到 1 之间"})
    if not dialogue:
        errors.append({"file": "完整逐句台词.jsonl", "location": "-", "message": "至少需要一句台词"})
    return errors
