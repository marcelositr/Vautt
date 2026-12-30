#!/usr/bin/env python3
"""Bootstrap de um vault novo a partir desta base.

Uso:
    python3 engine/tools/init.py <destino> [--name "Meu Projeto"]
                                    [--domains "Radio,Operacao,Arquivo"]

Cria no destino o esqueleto reproduzível: motor (contrato, templates,
validador e este bootstrap), MOC raiz, um stub e um MOC por domínio e uma
inbox de captura. Não copia nenhuma nota de conteúdo da base de origem:
domínio novo nasce vazio, pronto para a primeira nota de verdade.

Recusa destino existente e não vazio, salvo com --force, que apenas completa
o esqueleto: arquivo que já existe nunca é sobrescrito nem apagado.
Somente biblioteca padrão do Python 3.
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import sys
import unicodedata
from pathlib import Path

MOTOR_FILES = [
    ".gitignore",
    "engine/docs/CONTRATO.md",
    "engine/docs/REPRODUZIR.md",
    "engine/templates/Concept.md",
    "engine/templates/MOC.md",
    "engine/templates/Decision.md",
    "engine/tools/validate.py",
    "engine/tools/test_validate.py",
    "engine/tools/init.py",
    "engine/tools/test_init.py",
]

DEFAULT_DOMAINS = ["Fundamentos", "Operacao", "Arquivo"]
BASE_VERSION = "0.1.0"
RESERVED_DOMAINS = {"moc", "readme", "agents", "license", "inbox",
                    "templates", "tools", "docs", "engine"}


def domain_name(raw: str) -> str:
    """'Radioamadorismo' -> 'Radioamadorismo'; 'minha área' -> 'MinhaArea'."""
    ascii_only = unicodedata.normalize("NFKD", raw).encode("ascii", "ignore")
    words = re.findall(r"[A-Za-z0-9]+", ascii_only.decode())
    if not words:
        raise ValueError(f"nome de domínio inválido: {raw!r}")
    return "".join(word[:1].upper() + word[1:] for word in words)


def layer_name(domain: str) -> str:
    """'MinhaArea' -> 'minha_area' (camada do frontmatter)."""
    return re.sub(r"(?<!^)(?=[A-Z])", "_", domain).lower()


def write(path: Path, text: str) -> bool:
    """Escreve só se não existir. Bootstrap não come dado de ninguém."""
    if path.exists():
        return False
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return True


def license_text(owner: str) -> str:
    return f"""MIT License

Copyright (c) {owner}

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
"""


def stub(domain: str) -> str:
    return f"""---
title: {domain}
title_pt: {domain}
layer: {layer_name(domain)}
type: index
version: 1.0.0
tags:
  - {domain}
  - Index
description: {domain} domain of this knowledge base.
description_pt: Domínio {domain} desta base de conhecimento.
---

# {domain}

## Overview

Domínio {domain} desta base de conhecimento.

## Topics

See the [[{domain} MOC]] for the complete topic index.
"""


def domain_moc(domain: str) -> str:
    return f"""---
title: {domain} MOC
title_pt: {domain} — Mapa de Conteúdo
layer: {layer_name(domain)}
type: index
version: 1.0.0
tags:
  - {domain}
  - MOC
  - Index
description: Navigation hub for the {domain} domain.
description_pt: Hub de navegação do domínio {domain}.
---

# {domain} MOC

Domínio novo, ainda sem notas. A primeira nasce de `engine/templates/Concept.md`,
entra listada aqui com uma frase dizendo por que alguém a abre, e o validador
confere o resto.

## Reasoning Path

1. Comece pela primeira nota do domínio e ligue a próxima a partir dela.

## Cross-Domain Links

- [[MOC]] — voltar ao mapa raiz.
"""


def root_moc(name: str, domains: list) -> str:
    listing = "\n".join(
        f"### [[{domain}]]\n\nDomínio {domain}. Mapa: [[{domain} MOC]].\n"
        for domain in domains
    )
    return f"""---
title: {name} — Map of Content
title_pt: {name} — Mapa de Conteúdo
layer: meta
type: index
version: 1.0.0
tags:
  - Index
  - MOC
description: Entry point of the {name} knowledge base.
description_pt: Ponto de entrada da base de conhecimento {name}.
---

# {name} — Map of Content

Base de conhecimento gerada a partir do esqueleto AEGIS: contrato, mapas,
templates e validador. Comece por um domínio; não despeje o vault inteiro em
contexto nenhum.

## Domains

{listing}
## Capture

- [[Captura]] — inbox: jogue aqui primeiro, organize depois.
"""


def readme(name: str) -> str:
    return f"""# {name}

Base de conhecimento com governança, gerada a partir do esqueleto AEGIS
(contrato, mapas, templates e validador).

- **Humano:** abra a pasta no Obsidian ou editor Markdown e comece pelo
  `MOC.md`.
- **Agente de IA:** leia `AGENTS.md` primeiro e carregue só as notas
  relevantes para a tarefa.
- **Validar:** `python3 engine/tools/validate.py .`
- **Contrato das notas:** `engine/docs/CONTRATO.md`
- **Reproduzir em outro projeto:** `engine/docs/REPRODUZIR.md`

Dados pessoais e de projeto vivem no vault de quem usa, não na base
reproduzível.
"""


def agents(name: str) -> str:
    return f"""# AGENTS.md — regras para agentes neste repositório

Base de conhecimento **{name}**, gerada do esqueleto AEGIS.

1. Leia `MOC.md` para se localizar e `engine/docs/CONTRATO.md` antes de criar ou
   editar nota.
2. Abra só as notas relevantes para a tarefa, seguindo os MOCs.
3. Nota nova: frontmatter completo, nome de arquivo único em PascalCase,
   entrada no MOC do domínio e links pelo nome.
4. Dado pessoal não entra na base reproduzível.
5. Antes de entregar: `python3 engine/tools/validate.py .` verde.
"""


def captura() -> str:
    return """---
title: Capture
title_pt: Captura
layer: meta
type: process
version: 1.0.0
tags:
  - Inbox
  - Captura
description: Quick capture inbox; organizing comes later.
description_pt: Inbox de captura rápida; organizar vem depois.
---

# Captura

Jogue aqui qualquer coisa em segundos, sem classificar: ideia, link, erro,
decisão pendente. Captura que exige cadastro antes de usar é captura que
ninguém usa.

Na revisão, cada item vira nota no domínio certo (a partir de
`engine/templates/Concept.md`), decisão registrada (a partir de
`engine/templates/Decision.md`) ou lixo assumido. Inbox vazia é o estado normal;
inbox cheia é dívida visível, não vergonha escondida.

Volte pelo [[MOC]].
"""


def init(dest: Path, name: str, domains: list, force: bool = False,
         owner: str = None) -> list:
    source = Path(__file__).resolve().parent.parent.parent
    if len(set(domains)) != len(domains):
        raise ValueError(f"domínios duplicados: {domains}")
    reserved = RESERVED_DOMAINS.intersection(d.lower() for d in domains)
    if reserved:
        raise ValueError(f"nome de domínio reservado: {sorted(reserved)}")
    if dest.exists() and any(dest.iterdir()) and not force:
        raise FileExistsError(
            f"destino já existe e não está vazio: {dest} (use --force)")
    created = []

    for relative in MOTOR_FILES:
        origin = source / relative
        if origin.exists():
            target = dest / relative
            if not target.exists():
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(origin, target)
                created.append(relative)

    files = {
        "LICENSE": license_text(owner or name),
        "README.md": readme(name),
        "AGENTS.md": agents(name),
        "MOC.md": root_moc(name, domains),
        "inbox/Captura.md": captura(),
    }
    for domain in domains:
        files[f"{domain}.md"] = stub(domain)
        files[f"{domain}/{domain} MOC.md"] = domain_moc(domain)
    for relative, text in files.items():
        if write(dest / relative, text):
            created.append(relative)

    # Camadas dos domínios novos entram no contrato sem editar o validador.
    config = {"name": name,
              "base": {"name": "aegis-cos", "version": BASE_VERSION},
              "layers": [layer_name(d) for d in domains]}
    if write(dest / "aegis.json", json.dumps(config, indent=2) + "\n"):
        created.append("aegis.json")
    return sorted(created)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        description="Cria um vault novo a partir desta base")
    parser.add_argument("dest", help="pasta de destino do vault novo")
    parser.add_argument("--name", default="Minha Base",
                        help="nome da base nova")
    parser.add_argument("--domains", default=",".join(DEFAULT_DOMAINS),
                        help="domínios separados por vírgula")
    parser.add_argument("--owner", default=None,
                        help="titular da licença do vault novo (padrão: --name)")
    parser.add_argument("--force", action="store_true",
                        help="completa o esqueleto em destino não vazio, "
                             "sem sobrescrever arquivo existente")
    args = parser.parse_args(argv)

    try:
        domains = [domain_name(d) for d in args.domains.split(",") if d.strip()]
        created = init(Path(args.dest), args.name, domains, args.force,
                       owner=args.owner)
    except (ValueError, FileExistsError) as exc:
        print(f"erro: {exc}", file=sys.stderr)
        return 2

    print(f"vault criado em {args.dest} com {len(created)} arquivos")
    print("próximo passo: python3 engine/tools/validate.py .  (dentro do destino)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
