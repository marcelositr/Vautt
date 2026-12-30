# AGENTS.md — regras para agentes neste repositório

Este repositório é uma base de conhecimento com governança. Quem trabalha aqui,
humano ou IA, segue estas regras.

## Antes de qualquer tarefa

1. Leia `MOC.md` para se localizar nos domínios.
2. Leia `engine/docs/CONTRATO.md` antes de criar ou editar qualquer nota.
3. Abra só as notas relevantes para a tarefa. Não despeje o vault inteiro no
   contexto: siga os caminhos de raciocínio dos MOCs.

## Ao criar ou editar notas

- Frontmatter completo conforme o contrato. Sem exceção silenciosa: se um campo
  não se aplica, o contrato é que deve mudar, com registro do porquê.
- Link é wikilink pelo nome da nota: `[[NomeDaNota]]`. Nome de arquivo é
  identidade; renomear nota exige atualizar quem linka para ela.
- Nada de nome de arquivo duplicado em pastas diferentes: o link pelo nome fica
  ambíguo e o validador reprova.
- Nota nova entra no MOC do domínio. Nota fora do mapa é nota perdida.
- Conteúdo é regra de decisão, não enciclopédia: o que fazer, quando não fazer,
  como falha e com o que se relaciona.

## Fronteiras

- **Dados pessoais não entram aqui.** Projeto, decisão e nota de quem usa vivem
  no vault privado da pessoa. Este repositório é a base reproduzível.
- Não invente fonte, número ou citação. Afirmação sem origem deve ser marcada
  como opinião ou removida.
- Não apague nota sem decisão explícita do dono do repositório. Arquivar e
  destilar vêm antes de apagar.

## Antes de entregar

```sh
python3 engine/tools/validate.py .
python3 -m unittest discover -s engine/tools -p 'test_*.py'
python3 -m unittest discover -s engine/mcp/tests -p 'test_*.py'
```

Validador vermelho não se entrega. Se o erro é pré-existente e fora do escopo da
tarefa, registre no relatório da entrega em vez de esconder.
