# Vautt — governança para engenharia assistida por IA

Base de conhecimento e governança para agentes de IA e para quem trabalha com eles:
notas de engenharia ligadas em grafo, regras de decisão explícitas e validação
automática do próprio vault.

Não é um caderno de notas soltas. É um sistema com contrato: cada nota declara o
que é, a que camada pertence e com o que se relaciona; cada domínio tem um mapa
(MOC); e um validador reprova link quebrado, frontmatter fora do padrão e nota
órfã antes que a bagunça vire tradição.

## As três camadas

1. **Motor** — contrato, templates e validador (`engine/`: docs, templates e tools).
   É a parte reproduzível: outro projeto, mesmo de outro assunto, clona esta base.
2. **Base de conhecimento** — as notas de engenharia na raiz, organizadas por
   domínio, com `MOC.md` como ponto de entrada.
3. **Dados pessoais** — projetos, decisões e notas de quem usa. **Não vivem neste
   repositório.** Ficam num vault privado separado, que consome esta base.

Misturar as camadas é o erro que este desenho existe para evitar.

## Como usar

- **Humano:** abra a pasta no Obsidian (ou qualquer editor Markdown) e comece
  pelo `MOC.md`. Os links são wikilinks no estilo Obsidian, resolvidos pelo nome
  da nota.
- **Agente de IA:** conecte o servidor MCP e consulte antes de decidir:
  `route_task` devolve as notas relevantes com as regras e a justificativa.
  Instalação e configuração em `engine/docs/MCP.md`. Sem MCP, leia
  `AGENTS.md`, carregue o `MOC.md` e abra só as notas relevantes. O vault
  inteiro não cabe — nem deve caber — num contexto só.
- **Validar o vault:**

  ```sh
  python3 engine/tools/validate.py .
  ```

  Erro reprova (exit 1). Aviso não reprova, salvo com `--strict`.

## Como reproduzir em outro projeto

```sh
python3 engine/tools/init.py meu-vault --name "Meu Projeto" --domains "Radio,Operacao,Arquivo"
```

O bootstrap cria o esqueleto completo sem copiar nota de conteúdo nenhuma.
Detalhe, jeito manual e checklist de prova em ambiente limpo:
`engine/docs/REPRODUZIR.md`.

## Contrato das notas

Veja `engine/docs/CONTRATO.md`: frontmatter obrigatório, convenção de nomes, regras de
link, camadas e tipos aceitos. Nota fora do contrato é nota que o validador
reprova — e que o próximo leitor, humano ou IA, não consegue usar.

## Estado

Branch `base-reproduzivel`: motor separado em `engine/`, contrato com
prioridade por destilação e idioma padronizado (inglês canônico, português
completo no frontmatter), validador verde sobre o vault inteiro (260 notas,
0 erros, 0 avisos), bootstrap provado em diretório limpo e servidor MCP
somente leitura respondendo às seis ferramentas. Grátis e MIT. O merge na
`main` e a abertura do repositório são decisão do dono.

## Licença

MIT. Veja `LICENSE`.
