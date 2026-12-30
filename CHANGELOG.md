## Vautt v0.1.0

Base de governança para engenharia assistida por IA: regras de decisão com evidência, validador que mantém o vault honesto e servidor MCP para o agente consultar antes de decidir. Grátis e MIT.

### O que vem

- **Vault governado**: 261 notas em 15 domínios, frontmatter bilíngue (inglês canônico, português completo), prioridade por destilação e alcançabilidade cobrada pelo validador
- **Motor reproduzível** em `engine/`: contrato, templates, validador e bootstrap para criar vault novo de outro assunto
- **Servidor MCP somente leitura** (`vautt-mcp`): `list_domains`, `search_notes`, `get_rules`, `get_note`, `route_task`, `validate` — SDK oficial travado em `mcp==2.4.1`, Python 3.11+
- **POSIX com evidência**: 13 regras destiladas do laboratório ShVautt e workflow completo de portabilidade sem bashismo

### Instalar o MCP

```sh
pipx install .   # ou: uv tool install .
```

Configuração no cliente e detalhes em `engine/docs/MCP.md`.

### Estado honesto

0.1.0 é fundação: motor e governança sólidos, conteúdo em destilação conforme evidência real aparece. Regra nova entra quando há falha medida por trás, não por redação.
