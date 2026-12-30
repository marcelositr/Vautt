"""Servidor MCP do Vautt: casca fina sobre core.VaultIndex.

Uso: vautt-mcp --vault <pasta>   (transporte stdio, somente leitura)
SDK oficial do MCP, versão travada no pyproject.toml.
"""

from __future__ import annotations

import argparse
import os
from pathlib import Path

from mcp.server import MCPServer

try:
    from .core import VaultIndex
except ImportError:  # execução direta como script
    from core import VaultIndex

VAULT = Path(os.environ.get("VAUTT_VAULT", ".")).resolve()
index = VaultIndex(VAULT)

mcp = MCPServer("Vautt")


@mcp.tool()
def list_domains() -> list[dict]:
    """Lista os domínios da base com contagem de notas por prioridade."""
    return index.list_domains()


@mcp.tool()
def search_notes(query: str = "", layer: str = "", tag: str = "",
                 priority: str = "", limit: int = 10) -> list[dict]:
    """Busca notas por texto e filtros. Devolve só metadados, nunca o corpo."""
    return index.search_notes(query, layer, tag, priority, limit)


@mcp.tool()
def get_rules(note: str) -> dict:
    """Devolve a seção Rules de uma nota e seus pré-requisitos."""
    return index.get_rules(note)


@mcp.tool()
def get_note(note: str) -> dict:
    """Devolve a nota inteira em Markdown."""
    return index.get_note(note)


@mcp.tool()
def route_task(task: str, limit: int = 5) -> list[dict]:
    """Roteia uma tarefa para as notas relevantes, com Rules e justificativa."""
    return index.route_task(task, limit)


@mcp.tool()
def validate() -> dict:
    """Roda o validador da base e devolve erros, avisos e contagem."""
    return index.validate()


def main() -> None:
    parser = argparse.ArgumentParser(description="Vautt MCP (stdio, leitura)")
    parser.add_argument("--vault", default=str(VAULT),
                        help="pasta do vault (padrão: $VAUTT_VAULT ou .)")
    args = parser.parse_args()
    global index
    index = VaultIndex(Path(args.vault).resolve())
    mcp.run()


if __name__ == "__main__":
    main()
