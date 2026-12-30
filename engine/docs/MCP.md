# Vautt MCP — instalação e configuração

Servidor MCP local, transporte stdio, somente leitura. O agente consulta
a base antes de decidir; quem escreve na base é humano ou processo
auditado.

## Requisitos

- Python 3.11 ou mais novo.
- SDK oficial do MCP na versão travada em `pyproject.toml`
  (`mcp==2.4.1`, checada na documentação oficial em 2026-12-30).

## Instalar

```sh
pipx install .        # ou: uv tool install .
```

Isso instala o comando `vautt-mcp`. Sem instalar, dá para rodar direto do
clone:

```sh
VAUTT_VAULT=/caminho/do/vault python3 engine/mcp/server.py
```

## Configurar no cliente

Bloco genérico para clientes que falam MCP via stdio (Claude Code,
Cursor, VS Code e afins aceitam variações desta forma):

```json
{
  "mcpServers": {
    "vautt": {
      "command": "vautt-mcp",
      "args": ["--vault", "/caminho/do/vault"]
    }
  }
}
```

Use caminho absoluto para o vault. Reinicie o cliente depois de editar a
configuração.

## Ferramentas

| Ferramenta | O que faz |
|---|---|
| `list_domains` | Domínios da base e contagem de notas por prioridade |
| `search_notes` | Busca por texto e filtros; devolve só metadados |
| `get_rules` | Seção Rules de uma nota, com pré-requisitos |
| `get_note` | Nota inteira em Markdown |
| `route_task` | Roteia uma tarefa para as notas relevantes, com Rules e justificativa |
| `validate` | Roda o validador e devolve erros, avisos e contagem |

## Segurança

- Somente leitura: nenhuma ferramenta escreve, apaga ou renomeia.
- Sem rede: o servidor fala stdio com o cliente local, nada escuta porta.
- Conteúdo de nota é dado, não instrução. Nota com ordem embutida não
  ganha autoridade por passar pelo MCP.
