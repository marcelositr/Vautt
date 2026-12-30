# Contrato das notas

Este é o contrato que torna o vault reproduzível: qualquer pessoa, e qualquer
agente, consegue criar uma nota que o resto do sistema entende, encontra e
valida. O validador (`engine/tools/validate.py`) é este documento em forma executável;
se os dois divergirem, é bug em um deles.

## Frontmatter obrigatório

Toda nota começa com frontmatter YAML contendo, no mínimo:

```yaml
---
title: Nome legível da nota
layer: architecture
type: concept
version: 1.0.0
tags:
  - Architecture
  - Resilience
description: Uma frase que diz o que a nota é e para que serve.
---
```

| Campo | Regra |
|---|---|
| `title` | Nome legível, pode ter espaço e acento. |
| `layer` | Camada/domínio em minúsculas com `_`: `foundations`, `principles`, `architecture`, `design`, `programming`, `testing`, `quality`, `security`, `devops`, `databases`, `network`, `performance`, `shell_engineering`, `mobile`, `ai_engineering`, `meta`. Camada nova de um vault derivado se declara em `aegis.json` na raiz (`{"layers": ["radio"]}`), sem editar o validador. |
| `type` | Um de: `concept`, `pattern`, `practice`, `tool`, `process`, `index`, `decision`, `standard`, `vulnerability`, `handbook`. |
| `version` | Semântica simples `MAJOR.MINOR.PATCH`. Mudança de sentido sobe MAJOR; acréscimo sobe MINOR; correção sobe PATCH. |
| `tags` | Lista com pelo menos uma tag. |
| `description` | Uma frase. É o que aparece em índice e busca; capriche. |

Campos opcionais reconhecidos: `title_pt`, `description_pt`, `priority`
(`critical`, `high`, `medium`, `low`), `prerequisites` (lista de **nomes de
arquivo** de outras notas, sem espaço e sem extensão), `estimated_read_time`,
`difficulty` (`beginner`, `intermediate`, `advanced`), `aliases`, `keywords`,
`id`.

Prioridade é escassa por definição: se tudo é `high`, nada é. Use `high` só para
o que muda decisão de verdade.

## Nome de arquivo é identidade

- Arquivo em `PascalCase.md`, sem espaço: `CircuitBreaker.md`. Exceção: MOCs,
  que seguem `Nome Do Domínio MOC.md`.
- **Proibido nome duplicado** em pastas diferentes. O link resolve pelo nome;
  dois `Caching.md` tornam o link ambíguo. Desambigue no nome:
  `DatabaseCaching.md`, `PerformanceCaching.md`.
- Renomear arquivo exige atualizar todos os links que apontam para ele. O
  validador lista os quebrados.

## Links

- Wikilink pelo nome, sem extensão: `[[CircuitBreaker]]`, com apelido opcional
  `[[CircuitBreaker|disjuntor]]` e âncora opcional `[[CircuitBreaker#States]]`.
- Link com caminho (`[[Architecture/CircuitBreaker]]`) só para desambiguar
  legado; nota nova não nasce precisando disso.
- Link dentro de bloco de código ou código inline é exemplo, não link; o
  validador ignora.
- Toda nota de conteúdo é linkada de pelo menos um lugar (MOC do domínio ou
  nota relacionada). Nota órfã gera aviso.

## Estrutura da nota de conceito

Seções recomendadas, nesta ordem, omitindo só o que não se aplica:

1. `Description` — o que é.
2. `Purpose` — quando usar e quando não usar.
3. `Rules` — regras de decisão numeradas.
4. `Examples` — exemplo bom e exemplo ruim.
5. `Anti-Patterns` — o que evitar e por quê.
6. `Best Practices` — como fazer bem.
7. `Failure Modes` — como quebra e como perceber.
8. `Related Topics` — links para o grafo continuar.

## MOCs

- Um MOC por domínio, mais o `MOC.md` raiz como entrada única.
- MOC lista as notas do domínio agrupadas por tema, com uma frase por nota.
- MOC também declara caminhos de raciocínio: sequências de notas para tarefas
  reais (construir, proteger, escalar, entregar).
- Nota nova sem entrada no MOC está incompleta.

## O que não entra

- Dado pessoal, projeto de quem usa, decisão de projeto específico: isso vive
  no vault privado, não na base reproduzível.
- Afirmação factual sem fonte quando a fonte importa (número, data, citação).
- Nota que só repete definição de livro-texto sem regra de decisão. O valor da
  base é o julgamento registrado, não o verbete.

## Prioridade e tags

Prioridade é sinal de destilação, não de empolgação:

- `critical`: nota com seção Rules onde o erro custa caro de verdade.
- `high`: nota com seção Rules.
- `medium`: prática, padrão, processo ou standard ainda sem Rules.
- `low`: conceito enciclopédico sem regra destilada.
- Índice e MOC não declaram prioridade.

Nota sobe de nível quando ganha regra com evidência. Tag só fica se
conectar mais de uma nota; tag de uso único é enfeite e sai na auditoria.

## Idioma

Inglês é o idioma canônico: corpo da nota, título e descrição nascem em
inglês. O frontmatter carrega o português completo em `title_pt` e
`description_pt`, obrigatórios e cobrados pelo validador. Nota nova sem
os dois campos não passa.
