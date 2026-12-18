import json
import tempfile
import unittest
from pathlib import Path

from app.models import validate_episode
from app.storage import create_demo
from app.assets import inventory_assets, plan_episode, import_preview, register_asset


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


if __name__ == "__main__":
    unittest.main()
