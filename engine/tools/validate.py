#!/usr/bin/env python3
"""Validador do vault AEGIS.

Executa o contrato de engine/docs/CONTRATO.md sobre uma árvore de notas Markdown:

- frontmatter presente, com os campos obrigatórios e valores aceitos;
- nome de arquivo único (link resolve pelo nome; duplicado é ambíguo);
- wikilinks resolvendo para uma nota existente;
- pré-requisitos apontando para notas existentes;
- aviso para nota órfã (ninguém linka para ela).

Uso:
    python3 engine/tools/validate.py [raiz] [--strict]

Exit 0: sem erros. Exit 1: há erro (ou aviso, com --strict).
Somente biblioteca padrão do Python 3; sem dependência para instalar.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import defaultdict
from dataclasses import dataclass, field
from pathlib import Path

REQUIRED_FIELDS = ("title", "title_pt", "layer", "type", "version",
                   "tags", "description", "description_pt")
KNOWN_LAYERS = {
    "foundations", "principles", "architecture", "design", "programming",
    "testing", "quality", "security", "devops", "databases", "network",
    "performance", "shell_engineering", "mobile", "ai_engineering", "meta",
}
KNOWN_TYPES = {"concept", "pattern", "practice", "tool", "process", "index",
               "decision", "standard", "vulnerability", "handbook"}
KNOWN_PRIORITIES = {"critical", "high", "medium", "low"}
KNOWN_DIFFICULTIES = {"beginner", "intermediate", "advanced"}
# Pastas do motor: não são notas do vault e ficam fora da validação de conteúdo.
EXCLUDED_DIRS = {"engine", ".git", ".obsidian"}
# Arquivos da casca na raiz: documentação do repositório, não notas.
EXCLUDED_ROOT_FILES = {"README.md", "AGENTS.md", "LICENSE"}

WIKILINK_RE = re.compile(r"\[\[([^\]]+)\]\]")
INLINE_CODE_RE = re.compile(r"`[^`]*`")
VERSION_RE = re.compile(r"^\d+\.\d+\.\d+$")


@dataclass
class Note:
    path: Path          # caminho relativo à raiz do vault
    name: str           # nome do arquivo sem extensão (identidade do link)
    frontmatter: dict = field(default_factory=dict)
    links: list = field(default_factory=list)  # (linha, alvo bruto)


@dataclass
class Report:
    errors: list = field(default_factory=list)
    warnings: list = field(default_factory=list)

    def error(self, where: str, message: str) -> None:
        self.errors.append(f"ERRO  {where}: {message}")

    def warn(self, where: str, message: str) -> None:
        self.warnings.append(f"AVISO {where}: {message}")


def parse_frontmatter(text: str) -> dict | None:
    """Lê o subconjunto de YAML usado no contrato, sem dependência externa.

    Suporta `chave: valor`, lista em bloco (`- item`) e lista vazia (`[]`).
    Retorna None quando não há bloco de frontmatter.
    """
    if not text.startswith("---\n"):
        return None
    end = text.find("\n---", 4)
    if end == -1:
        return None
    data: dict = {}
    current_key = None
    for raw in text[4:end].splitlines():
        item = re.match(r"^\s+-\s+(.*)$", raw)
        if item and current_key:
            data.setdefault(current_key, [])
            if isinstance(data[current_key], list):
                data[current_key].append(item.group(1).strip())
            continue
        pair = re.match(r"^([A-Za-z_]+):\s*(.*)$", raw)
        if pair:
            current_key, value = pair.group(1), pair.group(2).strip()
            # Valor vazio pode abrir lista em bloco nas linhas seguintes.
            data[current_key] = [] if value in ("", "[]") else value
    return data


def extract_links(text: str) -> list:
    """Wikilinks fora de bloco de código e de código inline, com a linha."""
    links = []
    in_fence = False
    for number, line in enumerate(text.splitlines(), start=1):
        if line.lstrip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        clean = INLINE_CODE_RE.sub("", line)
        for match in WIKILINK_RE.finditer(clean):
            links.append((number, match.group(1).strip()))
    return links


def link_target(raw: str) -> str:
    """`[[Alvo|apelido]]` e `[[Alvo#seção]]` resolvem para `Alvo`."""
    return raw.split("|")[0].split("#")[0].strip()


def collect_notes(root: Path) -> list:
    notes = []
    for path in sorted(root.rglob("*.md")):
        relative = path.relative_to(root)
        if any(part in EXCLUDED_DIRS for part in relative.parts):
            continue
        if len(relative.parts) == 1 and relative.name in EXCLUDED_ROOT_FILES:
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        notes.append(Note(
            path=relative,
            name=path.stem,
            frontmatter=parse_frontmatter(text) or {},
            links=extract_links(text),
        ))
    return notes


def extra_layers(root: Path, report: Report) -> set:
    """Camadas próprias do vault, declaradas em aegis.json na raiz.

    É assim que um domínio novo entra no contrato sem editar o validador:
    {"layers": ["radio", "operacao"]}
    """
    config = root / "aegis.json"
    if not config.exists():
        return set()
    try:
        data = json.loads(config.read_text(encoding="utf-8"))
    except (ValueError, OSError) as exc:
        report.error("aegis.json", f"configuração inválida: {exc}")
        return set()
    layers = data.get("layers") or []
    return {str(layer) for layer in layers}


def check_frontmatter(note: Note, report: Report, known_layers: set) -> None:
    where = str(note.path)
    if not note.frontmatter:
        report.error(where, "sem frontmatter")
        return
    for field_name in REQUIRED_FIELDS:
        value = note.frontmatter.get(field_name)
        if value is None or value == "" or value == []:
            report.error(where, f"frontmatter sem '{field_name}'")
    layer = note.frontmatter.get("layer")
    if layer and layer not in known_layers:
        report.warn(where, f"layer fora do contrato: '{layer}'")
    note_type = note.frontmatter.get("type")
    if note_type and note_type not in KNOWN_TYPES:
        report.error(where, f"type fora do contrato: '{note_type}'")
    version = note.frontmatter.get("version")
    if version and not VERSION_RE.match(str(version)):
        report.error(where, f"version fora do padrão X.Y.Z: '{version}'")
    priority = note.frontmatter.get("priority")
    if priority and priority not in KNOWN_PRIORITIES:
        report.warn(where, f"priority fora do contrato: '{priority}'")
    difficulty = note.frontmatter.get("difficulty")
    if difficulty and difficulty not in KNOWN_DIFFICULTIES:
        report.warn(where, f"difficulty fora do contrato: '{difficulty}'")


def validate(root: Path) -> Report:
    report = Report()
    notes = collect_notes(root)
    known_layers = KNOWN_LAYERS | extra_layers(root, report)

    by_name: dict = defaultdict(list)
    by_path: dict = {}
    for note in notes:
        by_name[note.name].append(note)
        by_path[str(note.path.with_suffix(""))] = note

    for name, group in sorted(by_name.items()):
        if len(group) > 1:
            places = ", ".join(str(n.path) for n in group)
            report.error(name, f"nome de arquivo duplicado (link ambíguo): {places}")

    linked_names = set()
    for note in notes:
        check_frontmatter(note, report, known_layers)
        for line, raw in note.links:
            target = link_target(raw)
            if not target:
                continue
            resolved = by_path.get(target) or (
                by_name[target][0] if len(by_name.get(target, [])) == 1 else None
            )
            if resolved is None:
                if len(by_name.get(target, [])) > 1:
                    report.error(f"{note.path}:{line}",
                                 f"link ambíguo [[{raw}]]: nome duplicado")
                else:
                    report.error(f"{note.path}:{line}",
                                 f"link quebrado [[{raw}]]")
            else:
                linked_names.add(resolved.name)
        prerequisites = note.frontmatter.get("prerequisites") or []
        if isinstance(prerequisites, str):
            prerequisites = [prerequisites]
        for prerequisite in prerequisites:
            if prerequisite not in by_name:
                report.error(str(note.path),
                             f"pré-requisito inexistente: '{prerequisite}'")

    # Cobertura de mapa: nota em pasta com MOC precisa estar listada nele.
    # Quem navega pelo mapa não encontra o que o mapa não lista.
    for moc in notes:
        if not moc.name.endswith(" MOC"):
            continue
        folder = moc.path.parent
        listed = {link_target(raw) for _, raw in moc.links}
        for note in notes:
            if note.path.parent == folder and note is not moc \
                    and note.name not in listed:
                report.error(str(moc.path),
                             f"não lista [[{note.name}]] do próprio domínio")

    # Alcancabilidade: toda nota precisa ser alcançável a partir do MOC
    # raiz seguindo wikilinks. Nota que o mapa não alcança não existe
    # para quem navega.
    if "MOC" in by_name:
        seen, stack = set(), ["MOC"]
        while stack:
            current = stack.pop()
            if current in seen or current not in by_name:
                continue
            seen.add(current)
            stack.extend(link_target(raw)
                         for _, raw in by_name[current][0].links)
        for note in notes:
            if note.name not in seen:
                report.error(str(note.path),
                             "inalcançável a partir do MOC raiz")

    for note in notes:
        is_index = note.frontmatter.get("type") == "index" or "MOC" in note.name
        if note.name not in linked_names and not is_index:
            report.warn(str(note.path), "nota órfã: ninguém linka para ela")

    return report


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Valida o vault contra engine/docs/CONTRATO.md")
    parser.add_argument("root", nargs="?", default=".", help="raiz do vault")
    parser.add_argument("--strict", action="store_true",
                        help="avisos também reprovam")
    args = parser.parse_args(argv)

    root = Path(args.root)
    if not root.is_dir():
        print(f"raiz inexistente: {root}", file=sys.stderr)
        return 2

    notes = collect_notes(root)
    report = validate(root)
    for line in report.errors + report.warnings:
        print(line)
    print(f"\n{len(notes)} notas, {len(report.errors)} erros, "
          f"{len(report.warnings)} avisos")
    if report.errors or (args.strict and report.warnings):
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
