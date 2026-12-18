import json
import math
import tempfile
import unittest
import wave
from pathlib import Path

from app.models import validate_episode
from app.storage import create_demo
from app.assets import inventory_assets, plan_episode, import_preview, register_asset
from app.audio import build_audio_timeline


class DemoProjectTests(unittest.TestCase):
    def test_demo_is_valid_and_repeatable_check_is_safe(self):
        with tempfile.TemporaryDirectory() as temp:
            episode = Path(temp) / "体验工程"
            create_demo(episode)
            self.assertEqual(validate_episode(episode), [])
            with self.assertRaises(FileExistsError):
                create_demo(episode)

    def test_duplicate_id_and_caption_mismatch_are_reported(self):
        with tempfile.TemporaryDirectory() as temp:
            episode = Path(temp) / "demo"
            create_demo(episode)
            path = episode / "剧本/完整逐句台词.jsonl"
            rows = [json.loads(line) for line in path.read_text().splitlines()]
            rows[1]["id"] = rows[0]["id"]
            rows[1]["caption_segments"] = ["不匹配"]
            path.write_text("".join(json.dumps(row, ensure_ascii=False) + "\n" for row in rows))
            errors = validate_episode(episode)
            messages = " ".join(error["message"] for error in errors)
            self.assertIn("ID 重复", messages)
            self.assertIn("字幕分段拼接后必须等于口播文本", messages)

    def test_bad_jsonl_reports_line_number(self):
        with tempfile.TemporaryDirectory() as temp:
            episode = Path(temp) / "demo"
            create_demo(episode)
            path = episode / "剧本/完整逐句台词.jsonl"
            path.write_text("{broken\n", encoding="utf-8")
            errors = validate_episode(episode)
            self.assertTrue(any("第 1 行" in error["location"] for error in errors))

    def test_asset_plan_blocks_unknown_rights_and_path_traversal(self):
        with tempfile.TemporaryDirectory() as temp:
            episode = Path(temp) / "demo"
            create_demo(episode)
            manifest = episode / "素材/清单.jsonl"
            manifest.write_text(
                '{"id":"escape","type":"video","path":"../../secret.mp4","rights":"owned"}\n'
                '{"id":"unknown","type":"image","path":"","rights":"unknown"}\n', encoding="utf-8")
            states = {row["id"]: row["status"] for row in inventory_assets(episode)}
            self.assertEqual(states["escape"], "blocked")
            self.assertEqual(states["unknown"], "missing")
            self.assertFalse(plan_episode(episode)["ready_for_media"])

    def test_import_preview_is_read_only_inventory(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "clip.mp4").write_bytes(b"sample")
            (root / "run.py").write_text("raise RuntimeError('must not run')")
            result = import_preview(root)
            self.assertEqual(result["file_count"], 1)
            self.assertEqual(result["items"][0]["rights"], "unknown")

    def test_register_copies_file_and_persists_hash_and_rights(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            episode = root / "demo"
            create_demo(episode)
            source = root / "我的背景.mov"
            source.write_bytes(b"local media fixture")
            row = register_asset(episode, "bg-01", source, "video", "owned", "用户自制")
            self.assertTrue((episode / row["path"]).is_file())
            self.assertEqual(inventory_assets(episode)[-1]["status"], "ready")
            self.assertEqual(row["sha256"], __import__("hashlib").sha256(source.read_bytes()).hexdigest())

    def test_audio_build_sample_counts_subtitles_and_frames(self):
        with tempfile.TemporaryDirectory() as temp:
            episode = Path(temp) / "demo"
            create_demo(episode)
            lines_path = episode / "剧本/完整逐句台词.jsonl"
            lines = [json.loads(line) for line in lines_path.read_text().splitlines()]
            inventory_path = episode / "素材/清单.jsonl"
            assets = [json.loads(line) for line in inventory_path.read_text().splitlines()]
            for i, (frame_count, frequency) in enumerate(((88200, 440), (103635, 660)), 1):
                name = f"line{i}"
                source = episode / "素材/录音" / f"{name}.wav"
                with wave.open(str(source), "wb") as wav:
                    wav.setnchannels(1)
                    wav.setsampwidth(2)
                    wav.setframerate(22050)
                    frames = b"".join(int(8000 * math.sin(2 * math.pi * frequency * n / 22050)).to_bytes(2, "little", signed=True) for n in range(frame_count))
                    wav.writeframes(frames)
                assets.append({"id": name, "type": "audio", "path": f"素材/录音/{name}.wav", "rights": "owned"})
                lines[i - 1]["audio_asset"] = name
            inventory_path.write_text("".join(json.dumps(row, ensure_ascii=False) + "\n" for row in assets))
            lines_path.write_text("".join(json.dumps(row, ensure_ascii=False) + "\n" for row in lines))
            result = build_audio_timeline(episode)
            self.assertEqual(result["total_samples"], 220500)
            self.assertEqual(result["total_frames"], 300)
            self.assertEqual(len(result["captions"]), 4)
            self.assertAlmostEqual(result["utterances"][1]["start"], 4.3)
            with wave.open(str(episode / "配音/成片音轨/all.wav"), "rb") as wav:
                self.assertEqual(wav.getnframes(), 220500)


if __name__ == "__main__":
    unittest.main()
