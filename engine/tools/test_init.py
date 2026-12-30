"""Testes do bootstrap: vault gerado nasce válido e sem dado da origem."""

import tempfile
import unittest
from pathlib import Path

import init as bootstrap
import validate


class InitTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dest = Path(self.tmp.name) / "vault-novo"

    def tearDown(self):
        self.tmp.cleanup()

    def test_generated_vault_validates_clean(self):
        bootstrap.init(self.dest, "Base de Teste", ["Radio", "Operacao"])
        report = validate.validate(self.dest)
        self.assertEqual(report.errors, [])
        self.assertEqual(report.warnings, [])

    def test_motor_is_copied_and_content_is_not(self):
        bootstrap.init(self.dest, "Base de Teste", ["Radio"])
        self.assertTrue((self.dest / "engine/tools/validate.py").exists())
        self.assertTrue((self.dest / "engine/templates/Concept.md").exists())
        self.assertTrue((self.dest / "Radio/Radio MOC.md").exists())
        # Nenhuma nota de conteúdo da base de origem vaza para a cópia.
        self.assertFalse((self.dest / "Architecture").exists())
        self.assertFalse((self.dest / "Security").exists())

    def test_refuses_non_empty_destination(self):
        self.dest.mkdir(parents=True)
        (self.dest / "algo.txt").write_text("meu", encoding="utf-8")
        with self.assertRaises(FileExistsError):
            bootstrap.init(self.dest, "Base", ["Radio"])
        # E o arquivo de quem já estava lá continua intacto.
        self.assertEqual((self.dest / "algo.txt").read_text(), "meu")

    def test_force_never_overwrites_existing_files(self):
        bootstrap.init(self.dest, "Base", ["Radio"])
        moc = self.dest / "MOC.md"
        moc.write_text("mapa que eu construí", encoding="utf-8")
        created = bootstrap.init(self.dest, "Base", ["Radio", "Arquivo"],
                                 force=True)
        self.assertEqual(moc.read_text(encoding="utf-8"),
                         "mapa que eu construí")
        self.assertIn("Arquivo.md", created)

    def test_license_belongs_to_new_owner(self):
        bootstrap.init(self.dest, "Base", ["Radio"], owner="Fulana de Tal")
        license_text = (self.dest / "LICENSE").read_text(encoding="utf-8")
        self.assertIn("Copyright (c) Fulana de Tal", license_text)

    def test_reserved_domain_names_are_refused_any_case(self):
        for raw in ("MOC", "README", "Agents", "inbox"):
            with self.assertRaises(ValueError):
                bootstrap.init(self.dest, "Base",
                               [bootstrap.domain_name(raw)])

    def test_domain_name_sanitizes(self):
        self.assertEqual(bootstrap.domain_name("minha área"), "MinhaArea")
        self.assertEqual(bootstrap.layer_name("MinhaArea"), "minha_area")


if __name__ == "__main__":
    unittest.main()
