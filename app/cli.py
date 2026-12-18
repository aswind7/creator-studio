from __future__ import annotations

import argparse
import json
import shutil
import sys
from pathlib import Path

from .assets import import_preview, plan_episode, register_asset
from .audio import build_audio_timeline
from .models import validate_episode
from .storage import create_demo


def doctor() -> list[dict[str, str]]:
    checks = [
        ("Python", f"{sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}", sys.version_info >= (3, 11)),
        ("FFmpeg", shutil.which("ffmpeg") or "未安装", bool(shutil.which("ffmpeg"))),
        ("ffprobe", shutil.which("ffprobe") or "未安装", bool(shutil.which("ffprobe"))),
    ]
    return [{"name": name, "value": value, "status": "ok" if ok else "missing"} for name, value, ok in checks]


def main() -> None:
    parser = argparse.ArgumentParser(prog="creator-studio", description="本地自媒体制作工作台")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("doctor", help="检查运行环境")
    demo = sub.add_parser("demo", help="创建可编辑的体验工程")
    demo.add_argument("--out", type=Path, required=True)
    validate = sub.add_parser("validate", help="检查一期工程")
    validate.add_argument("--episode", type=Path, required=True)
    plan = sub.add_parser("plan", help="预览素材与制作缺项")
    plan.add_argument("--episode", type=Path, required=True)
    importer = sub.add_parser("import-preview", help="只读扫描旧项目，生成迁移清单")
    importer.add_argument("--source", type=Path, required=True)
    add_asset = sub.add_parser("add-asset", help="复制素材到本期并记录哈希与授权状态")
    add_asset.add_argument("--episode", type=Path, required=True)
    add_asset.add_argument("--id", required=True)
    add_asset.add_argument("--file", type=Path, required=True)
    add_asset.add_argument("--type", choices=("video", "audio", "image", "font", "pack", "document"), required=True)
    add_asset.add_argument("--rights", choices=("owned", "licensed", "unknown"), required=True)
    add_asset.add_argument("--origin", required=True)
    audio_build = sub.add_parser("audio-build", help="从逐句 WAV 生成总音轨、字幕和时间轴")
    audio_build.add_argument("--episode", type=Path, required=True)
    args = parser.parse_args()

    if args.command == "doctor":
        checks = doctor()
        print(json.dumps(checks, ensure_ascii=False, indent=2))
        print("环境检查完成。缺失的媒体工具会影响视频导出，其他功能仍可使用。")
        return
    if args.command == "demo":
        create_demo(args.out)
        print(f"体验工程已创建：{args.out.resolve()}")
        return
    if args.command == "import-preview":
        print(json.dumps(import_preview(args.source), ensure_ascii=False, indent=2))
        return
    if args.command == "add-asset":
        row = register_asset(args.episode, args.id, args.file, args.type, args.rights, args.origin)
        print(json.dumps(row, ensure_ascii=False, indent=2))
        return
    if args.command == "audio-build":
        timeline = build_audio_timeline(args.episode)
        print(f"音轨已生成：{timeline['duration']:.3f} 秒，{timeline['total_frames']} 帧，{len(timeline['utterances'])} 句，{len(timeline['captions'])} 段字幕")
        return
    episode = args.episode.expanduser().resolve()
    errors = validate_episode(episode)
    if errors:
        for issue in errors:
            print(f"错误 {issue['file']} · {issue['location']} · {issue['message']}")
        raise SystemExit(1)
    print(f"工程有效：{episode}")
    if args.command == "plan":
        print(json.dumps(plan_episode(episode), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
