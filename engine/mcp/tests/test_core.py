"""Testes do núcleo do Vautt MCP sobre o vault real do repositório."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from core import VaultIndex  # noqa: E402

ROOT = Path(__file__).resolve().parents[3]


class CoreTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.index = VaultIndex(ROOT)

    def test_domains_cover_all_notes(self):
        total = sum(d["notes"] for d in self.index.list_domains())
        self.assertEqual(total, len(self.index.notes))

    def test_search_returns_metadata_only(self):
        results = self.index.search_notes("posix shell")
        self.assertTrue(results)
        for result in results:
            self.assertNotIn("markdown", result)
            self.assertIn("has_rules", result)

    def test_posix_note_has_thirteen_rules(self):
        rules = self.index.get_rules("POSIXShell")
        self.assertTrue(rules["has_rules"])
        numbered = [line for line in rules["rules"].splitlines()
                    if line[:2].rstrip(".").isdigit()]
        self.assertGreaterEqual(len(numbered), 13)

    def test_route_task_posix_puts_shell_first(self):
        routed = self.index.route_task(
            "write a portable POSIX shell script without bashisms")
        self.assertTrue(routed)
        names = [item["name"] for item in routed]
        self.assertIn("POSIXShell", names)

    def test_missing_note_is_honest_error(self):
        with self.assertRaises(KeyError):
            self.index.get_note("NotaQueNaoExiste")

    def test_validate_is_green(self):
        report = self.index.validate()
        self.assertEqual(report["errors"], [])


if __name__ == "__main__":
    unittest.main()
