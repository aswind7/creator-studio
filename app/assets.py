from __future__ import annotations

import hashlib
import json
import re
import shutil
import tempfile
from pathlib import Path

from .models import read_jsonl


def file_sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as source:
        for block in iter(lambda: source.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def register_asset(episode: Path, asset_id: str, source: Path, asset_type: str, rights: str, origin: str) -> dict[str, str]:
    episode = episode.resolve()
    source = source.expanduser().resolve(strict=True)
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]{0,63}", asset_id):
        raise ValueError("素材 ID 仅允许字母、数字、下划线和短横线，长度不超过 64")
    if asset_type not in {"video", "audio", "image", "font", "pack", "document"}:
        raise ValueError("不支持的素材类型")
    if rights not in {"owned", "licensed", "unknown"}:
        raise ValueError("授权状态只能是 owned、licensed 或 unknown")
    manifest_path = episode / "素材/清单.jsonl"
    rows, errors = read_jsonl(manifest_path)
    if errors:
        raise ValueError("素材清单格式错误，无法安全登记")
    if any(row.get("id") == asset_id for row in rows):
        raise FileExistsError(f"素材 ID 已存在：{asset_id}")
    target_dir = episode / "素材/导入"
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / f"{asset_id}{source.suffix.lower()}"
    if target.exists():
        raise FileExistsError(f"目标素材已存在：{target}")
    temporary = target.with_name(target.name + ".partial")
    try:
        shutil.copy2(source, temporary)
        actual_hash = file_sha256(temporary)
        temporary.replace(target)
    finally:
        temporary.unlink(missing_ok=True)
    row = {"id": asset_id, "type": asset_type, "path": str(target.relative_to(episode)),
           "origin": origin, "rights": rights, "sha256": actual_hash}
    updated = rows + [row]
    manifest_path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile("w", encoding="utf-8", dir=manifest_path.parent, delete=False) as stream:
        temp_manifest = Path(stream.name)
        stream.write("".join(json.dumps(item, ensure_ascii=False) + "\n" for item in updated))
        stream.flush()
    temp_manifest.replace(manifest_path)
    return row


def inventory_assets(episode: Path) -> list[dict[str, str]]:
    rows, errors = read_jsonl(episode / "素材/清单.jsonl")
    report = [{"id": "-", "status": "invalid", "message": x["message"]} for x in errors]
    seen: set[str] = set()
    for row in rows:
        asset_id = row.get("id")
        if not isinstance(asset_id, str) or not asset_id.strip():
            report.append({"id": "-", "status": "invalid", "message": "素材 ID 必须是非空字符串"})
            continue
        if asset_id in seen:
            report.append({"id": asset_id, "status": "invalid", "message": "素材 ID 重复"})
            continue
        seen.add(asset_id)
        relative = row.get("path", "")
        if not relative:
            report.append({"id": asset_id, "status": "missing", "message": "尚未关联文件"})
            continue
        candidate = (episode / relative).resolve()
        try:
            candidate.relative_to(episode.resolve())
        except ValueError:
            report.append({"id": asset_id, "status": "blocked", "message": "文件路径必须位于本期工程目录内"})
            continue
        if not candidate.is_file():
            report.append({"id": asset_id, "status": "missing", "message": "文件不存在"})
            continue
        actual = file_sha256(candidate)
        expected = row.get("sha256")
        if expected and expected != actual:
            report.append({"id": asset_id, "status": "changed", "message": "文件与记录的 SHA-256 不一致"})
        else:
            rights = row.get("rights", "unknown")
            status = "ready" if rights in ("owned", "licensed") else "rights-review"
            report.append({"id": asset_id, "status": status, "message": f"文件可读，授权状态：{rights}"})
    return report


def import_preview(source: Path) -> dict[str, object]:
    """Read-only listing for migration. Does not follow symlinks or run project code."""
    source = source.expanduser().resolve()
    if not source.is_dir():
        raise NotADirectoryError(source)
    media = []
    for path in sorted(source.rglob("*")):
        if path.is_symlink() or not path.is_file():
            continue
        if path.suffix.lower() in {".mp4", ".mov", ".wav", ".mp3", ".png", ".jpg", ".jpeg", ".jsonl", ".md"}:
            media.append({"name": str(path.relative_to(source)), "bytes": path.stat().st_size, "sha256": file_sha256(path), "rights": "unknown"})
    return {"source": str(source), "file_count": len(media), "items": media, "warning": "只读扫描，未执行脚本；请确认授权后再迁移"}


def plan_episode(episode: Path) -> dict[str, object]:
    rows, parse_errors = read_jsonl(episode / "剧本/完整逐句台词.jsonl")
    assets = inventory_assets(episode)
    missing_voice = [row.get("id", "?") for row in rows if not row.get("audio_asset")]
    blockers = [item for item in assets if item["status"] in {"missing", "blocked", "invalid", "changed"}]
    rights = [item for item in assets if item["status"] == "rights-review"]
    return {"episode": episode.name, "lines": len(rows), "missing_voice_ids": missing_voice, "assets": assets,
            "errors": parse_errors, "blockers": blockers, "rights_review": rights,
            "ready_for_media": not blockers and not rights and not missing_voice and not parse_errors}
