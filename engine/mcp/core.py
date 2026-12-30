"""Núcleo do Vautt MCP: índice, busca e roteador sobre o vault.

Somente stdlib e somente leitura. O servidor MCP (server.py) é uma casca
fina sobre este módulo; a lógica testável mora aqui.
"""

from __future__ import annotations

import re
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
import validate as vault_validate  # noqa: E402

PRIORITY_WEIGHT = {"critical": 40, "high": 30, "medium": 15, "low": 5}


class VaultIndex:
    """Índice em memória do vault: metadados, links e seções Rules."""

    def __init__(self, root: Path):
        self.root = Path(root)
        self.notes = vault_validate.collect_notes(self.root)
        self.by_name = {note.name: note for note in self.notes}

    def _text(self, note) -> str:
        return (self.root / note.path).read_text(encoding="utf-8")

    def has_rules(self, note) -> bool:
        return "## Rules" in self._text(note)

    def metadata(self, note) -> dict:
        fm = note.frontmatter
        return {
            "name": note.name,
            "title": fm.get("title"),
            "title_pt": fm.get("title_pt"),
            "layer": fm.get("layer"),
            "type": fm.get("type"),
            "priority": fm.get("priority"),
            "description": fm.get("description"),
            "tags": fm.get("tags") or [],
            "has_rules": self.has_rules(note),
            "prerequisites": fm.get("prerequisites") or [],
        }

    def list_domains(self) -> list[dict]:
        domains = {}
        for note in self.notes:
            layer = note.frontmatter.get("layer") or "meta"
            entry = domains.setdefault(
                layer, {"layer": layer, "notes": 0, "priorities": Counter()})
            entry["notes"] += 1
            entry["priorities"][note.frontmatter.get("priority")] += 1
        return [
            {"layer": d["layer"], "notes": d["notes"],
             "priorities": {str(k): v for k, v in d["priorities"].items()}}
            for d in sorted(domains.values(), key=lambda d: d["layer"])
        ]

    def search_notes(self, query: str = "", layer: str = "",
                     tag: str = "", priority: str = "",
                     limit: int = 10) -> list[dict]:
        terms = [t for t in re.split(r"\W+", query.lower()) if t]
        scored = []
        for note in self.notes:
            fm = note.frontmatter
            if layer and fm.get("layer") != layer:
                continue
            if priority and fm.get("priority") != priority:
                continue
            if tag and tag not in (fm.get("tags") or []):
                continue
            haystack = " ".join(str(fm.get(k) or "") for k in
                                ("title", "title_pt", "description",
                                 "description_pt")).lower()
            haystack += " " + note.name.lower()
            hits = sum(1 for t in terms if t in haystack)
            if terms and hits == 0:
                continue
            score = hits * 10 + PRIORITY_WEIGHT.get(fm.get("priority"), 0)
            if self.has_rules(note):
                score += 10
            scored.append((score, note))
        scored.sort(key=lambda item: (-item[0], item[1].name))
        return [self.metadata(note) for _, note in scored[:limit]]

    def get_rules(self, name: str) -> dict:
        note = self.by_name.get(name)
        if note is None:
            raise KeyError(f"nota não encontrada: {name}")
        text = self._text(note)
        match = re.search(r"^## Rules\s*$(.*?)(?=^## |\Z)", text,
                          flags=re.M | re.S)
        return {
            "name": name,
            "has_rules": match is not None,
            "rules": match.group(1).strip() if match else "",
            "prerequisites": note.frontmatter.get("prerequisites") or [],
        }

    def get_note(self, name: str) -> dict:
        note = self.by_name.get(name)
        if note is None:
            raise KeyError(f"nota não encontrada: {name}")
        return {"name": name, "markdown": self._text(note)}

    def route_task(self, task: str, limit: int = 5) -> list[dict]:
        results = []
        seen = set()
        for meta in self.search_notes(task, limit=limit):
            chain = []
            for prereq in meta["prerequisites"]:
                if prereq in self.by_name and prereq not in seen:
                    chain.append(prereq)
                    seen.add(prereq)
            rules = self.get_rules(meta["name"])
            results.append({
                "name": meta["name"],
                "why": (f"prioridade {meta['priority']}, "
                        f"{'com Rules' if meta['has_rules'] else 'sem Rules'}"
                        f", camada {meta['layer']}"),
                "read_first": chain,
                "rules": rules["rules"],
            })
            seen.add(meta["name"])
        return results

    def validate(self) -> dict:
        report = vault_validate.validate(self.root)
        return {
            "notes": len(self.notes),
            "errors": report.errors,
            "warnings": report.warnings,
        }
