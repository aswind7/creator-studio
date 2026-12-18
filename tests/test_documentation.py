import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class DocumentationTests(unittest.TestCase):
    def test_schemas_and_presets_are_valid_json(self):
        files = list((ROOT / "schemas").glob("*.schema.json")) + list((ROOT / "presets").glob("*.json"))
        self.assertGreaterEqual(len(files), 6)
        for path in files:
            with self.subTest(path=path.name):
                parsed = json.loads(path.read_text(encoding="utf-8"))
                self.assertIsInstance(parsed, dict)

    def test_dialogue_template_captions_match_spoken_text(self):
        path = ROOT / "templates/dialogue-episode/dialogue.jsonl"
        rows = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]
        self.assertTrue(rows)
        for row in rows:
            self.assertEqual("".join(row["caption_segments"]), row["text"])

    def test_bilingual_readmes_and_project_docs_exist(self):
        self.assertTrue((ROOT / "README.md").is_file())
        self.assertTrue((ROOT / "README.zh-CN.md").is_file())
        for name in ("workflow.md", "architecture.md", "content-schema.md", "media-and-backgrounds.md", "security-and-privacy.md", "roadmap.md"):
            self.assertTrue((ROOT / "docs" / name).is_file(), name)


if __name__ == "__main__":
    unittest.main()
