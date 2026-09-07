---
name: deck-guia-do-paciente
description: >-
  Monta ou revisa apresentações do Guia do Paciente sobre o template institucional
  da marca. Use quando pedirem deck, slides, apresentação ou pptx do Guia do
  Paciente ou do GDP, quando mencionarem o template institucional, a moldura de
  canto arredondado, ou quando colarem conteúdo pedindo para virar slide da marca.
---

# deck-guia-do-paciente

Binding. Método no `rumbo-core`. Leia antes `${CLAUDE_PLUGIN_ROOT}/contexto/perfil.md`
e `${CLAUDE_PLUGIN_ROOT}/contexto/sistema-visual.md`, que traz a gramática das 18 páginas.

## ENTRADAS

- Template `Guia do Paciente PPT Presentation.pptx`, 18 slides. Não versionado aqui
  (12 MB): peça o caminho. Tema para quadro avulso em `${CLAUDE_PLUGIN_ROOT}/temas/`.

## SAÍDAS

- `.pptx` preenchido a partir do template, duplicando a página cuja função bate com o
  que se quer dizer.

## DESVIOS

- **Este deck é preenchido, não gerado.** A identidade está em imagens full-bleed e
  formas do Google Slides, não em vetor reproduzível. O motor `base.js` do `rumbo-deck`
  só entra para um quadro avulso, colado dentro do template.
- Antes de montar, cheque as três armadilhas de `sistema-visual.md`: sub-título acima
  do título, a moldura que não se mexe, e a ausência de linha de fonte e etiqueta de
  quadro que o método exige em slide com número.

## DELEGAÇÃO

Carregue a skill `rumbo-deck` e execute o fluxo dela com o binding acima. Onde o método
conflitar com este arquivo, **este arquivo vence**.
