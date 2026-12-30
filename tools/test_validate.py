"""Testes do validador: vault mínimo montado em diretório temporário."""

import tempfile
import unittest
from pathlib import Path

import validate


def write_note(root: Path, relative: str, body: str, **frontmatter) -> None:
    fields = {
        "title": Path(relative).stem,
        "layer": "architecture",
        "type": "concept",
        "version": "1.0.0",
        "title_pt": Path(relative).stem,
        "description": "Test note.",
        "description_pt": "Nota de teste.",
    }
    fields.update(frontmatter)
    lines = ["---"]
    for key, value in fields.items():
        lines.append(f"{key}: {value}")
    lines += ["tags:", "  - Test", "---", "", body, ""]
    path = root / relative
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines), encoding="utf-8")


class ValidateTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def test_valid_vault_passes(self):
        write_note(self.root, "MOC.md", "Veja [[Alpha]].", type="index", layer="meta")
        write_note(self.root, "Domain/Alpha.md", "Veja [[MOC]].")
        report = validate.validate(self.root)
        self.assertEqual(report.errors, [])
        self.assertEqual(report.warnings, [])

    def test_broken_link_is_error_with_line(self):
        write_note(self.root, "Alpha.md", "Veja [[NaoExiste]].")
        report = validate.validate(self.root)
        self.assertTrue(any("link quebrado" in e for e in report.errors))

    def test_link_in_code_is_ignored(self):
        write_note(self.root, "Alpha.md",
                   "Exemplo: `[[NaoExiste]]`\n\n```\n[[TambemNao]]\n```")
        report = validate.validate(self.root)
        self.assertFalse(any("link quebrado" in e for e in report.errors))

    def test_duplicate_name_is_error(self):
        write_note(self.root, "A/Caching.md", "Um.")
        write_note(self.root, "B/Caching.md", "Outro.")
        report = validate.validate(self.root)
        self.assertTrue(any("duplicado" in e for e in report.errors))

    def test_missing_frontmatter_is_error(self):
        (self.root / "Solta.md").write_text("# Sem frontmatter\n", encoding="utf-8")
        report = validate.validate(self.root)
        self.assertTrue(any("sem frontmatter" in e for e in report.errors))

    def test_orphan_is_warning_not_error(self):
        write_note(self.root, "Domain/Alpha.md", "Veja [[Beta]].")
        write_note(self.root, "Domain/Beta.md", "Sozinha.")
        report = validate.validate(self.root)
        self.assertEqual(report.errors, [])
        self.assertTrue(any("órfã" in w for w in report.warnings))

    def test_invalid_aegis_json_is_error_not_silence(self):
        write_note(self.root, "MOC.md", "Veja [[Alpha]].", type="index",
                   layer="meta")
        write_note(self.root, "Domain/Alpha.md", "Veja [[MOC]].")
        (self.root / "aegis.json").write_text("{quebrado", encoding="utf-8")
        report = validate.validate(self.root)
        self.assertTrue(any("aegis.json" in e for e in report.errors))

    def test_note_missing_from_domain_moc_is_error(self):
        write_note(self.root, "Domain/Domain MOC.md", "Mapa vazio.",
                   type="index")
        write_note(self.root, "Domain/Alpha.md", "Veja [[Domain MOC]].")
        report = validate.validate(self.root)
        self.assertTrue(any("não lista" in e for e in report.errors))

    def test_unreachable_note_is_error(self):
        write_note(self.root, "MOC.md", "Mapa sem links.", type="index",
                   layer="meta")
        write_note(self.root, "Domain/Alpha.md", "Veja [[MOC]].")
        report = validate.validate(self.root)
        self.assertTrue(any("inalcançável" in e for e in report.errors))

    def test_missing_prerequisite_is_error(self):
        write_note(self.root, "Alpha.md", "Texto.")
        path = self.root / "Alpha.md"
        text = path.read_text(encoding="utf-8").replace(
            "tags:", "prerequisites:\n  - Fantasma\ntags:")
        path.write_text(text, encoding="utf-8")
        report = validate.validate(self.root)
        self.assertTrue(any("pré-requisito" in e for e in report.errors))


if __name__ == "__main__":
    unittest.main()
