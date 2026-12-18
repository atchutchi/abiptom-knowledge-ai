import tempfile
import unittest
from pathlib import Path
from knowledge_ai.core import scan, report

class ScanTests(unittest.TestCase):
    def test_explicit_reference_flags_article(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "login.md").write_text("Affected file: src/auth/login.ts", encoding="utf-8")
            result = scan(["src/auth/login.ts"], root)
            self.assertEqual(len(result), 1)
            self.assertEqual(result[0].article, "login.md")
            self.assertEqual(result[0].status, "review_required")

    def test_unrelated_change_is_ignored(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "login.md").write_text("src/auth/login.ts", encoding="utf-8")
            self.assertEqual(scan(["src/billing/invoice.ts"], root), [])

    def test_does_not_modify_articles(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            file = root / "guide.md"
            file.write_text("src/api/users.ts", encoding="utf-8")
            report(["src/api/users.ts"], root)
            self.assertEqual(file.read_text(encoding="utf-8"), "src/api/users.ts")

    def test_missing_directory_raises(self):
        with self.assertRaises(ValueError):
            scan(["x"], Path("/definitely-not-an-existing-knowledge-directory"))

if __name__ == "__main__":
    unittest.main()
