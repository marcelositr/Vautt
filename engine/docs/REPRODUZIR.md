# Reproduzir esta base em outro projeto

A ideia reproduzível não é o conteúdo de engenharia. É o esqueleto: contrato,
mapas, templates e validador, com uma base de conhecimento ligada em grafo que
humano e agente conseguem navegar sem despejar tudo no contexto.

Serve para outro assunto — radioamadorismo, meliponicultura, um produto, uma
equipe — trocando as notas e mantendo o motor.

## O que copiar

```text
README.md          (adaptar título e descrição)
AGENTS.md          (adaptar fronteiras, se mudarem)
LICENSE            (trocar titular/licença se for outro dono)
engine/docs/CONTRATO.md   (adaptar camadas e tipos ao assunto)
engine/docs/REPRODUZIR.md (este arquivo)
engine/templates/         (conceito, MOC e decisão)
engine/tools/validate.py  (o porteiro; sem dependência além da stdlib do Python 3)
engine/tools/test_validate.py
MOC.md             (reescrever os domínios)
```

## O que não copiar

- As notas de conteúdo, salvo como exemplo de formato. Base nova nasce com os
  domínios do assunto novo, nem que comecem com três notas cada.
- Qualquer dado pessoal. Se a cópia carrega a vida de alguém, a fronteira
  falhou.

## Passo a passo

Jeito rápido, com o bootstrap:

```sh
git clone -b base-reproduzivel <url-deste-repo> aegis-cos
python3 aegis-cos/engine/tools/init.py meu-vault --name "Meu Projeto" --domains "Radio,Operacao,Arquivo"
cd meu-vault
python3 engine/tools/validate.py .
python3 -m unittest discover -s engine/tools -p 'test_*.py'
```

O `init.py` copia o motor, cria MOC raiz, stub e MOC por domínio, inbox de
captura e o `aegis.json` com as camadas dos domínios novos. Nenhuma nota de
conteúdo da origem é copiada. Destino existente e não vazio é recusado, salvo
com `--force`.

Jeito manual, para entender o esqueleto:

1. Crie o repositório novo e copie o esqueleto acima.
2. Defina os domínios do assunto e registre as camadas em `engine/docs/CONTRATO.md`.
3. Crie uma pasta por domínio e um MOC por domínio a partir de
   `engine/templates/MOC.md`.
4. Escreva o `MOC.md` raiz: domínios, uma frase por domínio e os caminhos de
   raciocínio das tarefas reais daquele assunto.
5. Escreva as primeiras notas a partir de `engine/templates/Concept.md`. Regra de
   decisão primeiro; verbete depois, se sobrar fôlego.
6. Rode o validador e os testes:

   ```sh
   python3 engine/tools/validate.py .
   python3 -m unittest discover -s engine/tools -p 'test_*.py'
   ```

7. Abra no Obsidian (ou editor Markdown) e navegue só pelos links a partir do
   `MOC.md`. Se precisou usar a busca de arquivos para achar uma nota, o mapa
   falhou; conserte o mapa.

## Prova de reprodução

Reproduzível se prova em ambiente limpo, não na máquina de quem fez:

- [ ] Clone novo, sem configuração local herdada.
- [ ] Validador verde e testes verdes.
- [ ] Uma pessoa que não conhece o projeto acha uma nota de cada domínio só
      seguindo links do `MOC.md`.
- [ ] Um agente, lendo só `AGENTS.md` + `MOC.md`, sabe onde criar uma nota nova
      e o validador aprova a nota que ele criou.
- [ ] Nenhum dado pessoal do projeto de origem na cópia.

Se algum item falha, o que falta é contrato, mapa ou template — não mais nota.
