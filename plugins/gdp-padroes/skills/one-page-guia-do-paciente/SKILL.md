---
name: one-page-guia-do-paciente
description: >-
  Monta e publica o one page e o roadmap de um squad do Guia do Paciente, com
  indicadores e ação e decisão, guiando a conversa etapa por etapa. Com a chave do
  ProductOps publica lá, com link público; sem ela, num artifact do Claude. Use
  quando pedirem o one page do Guia do Paciente ou do GDP, o roadmap do produto,
  "o que mudou essa semana no Guia do Paciente", atualizar o roadmap com o que
  está no Linear, publicar os indicadores do produto, ou preparar o status de
  produto do GDP.
---

# one-page-guia-do-paciente

> **Onde estão os arquivos.** `${CLAUDE_PLUGIN_ROOT}` é a raiz do plugin gdp-padroes:
> a pasta que contém `contexto/`, `temas/` e `skills/`, duas acima deste SKILL.md. O
> Claude Code a define. Em outro agente (o Codex, por exemplo), troque pela raiz real
> ao ler um caminho e ao rodar um comando, ou defina a variável no mesmo comando:
> `CLAUDE_PLUGIN_ROOT=<raiz> node ...`. Os arquivos do método são do `rumbo-core`, e a
> skill dele os resolve pela raiz dele.

Binding. **Antes de tudo**, confira se a skill `rumbo-one-page` está entre as suas, com
ou sem o prefixo `rumbo-core:`. Se não estiver, pare e diga: falta o plugin
`rumbo-core@rumbo`, ou ele está numa versão anterior à 0.12, que não tinha esta skill.
Instalar: `/plugin marketplace add Rumbo-Builders/product-skills` e
`/plugin install rumbo-core@rumbo`. Atualizar: `/plugin marketplace update rumbo`. Sem
o método não há condução nem régua. Não
improvise um one page sem ele.

Leia `${CLAUDE_PLUGIN_ROOT}/contexto/perfil.md` e `${CLAUDE_PLUGIN_ROOT}/contexto/conectores.md`.

## ENTRADAS

- **O squad é de quem gera.** Pergunte de quem é o documento, como o método manda.
  Nada aqui fixa squad, desenho ou aba.
- **Com a chave do ProductOps** (ver `contexto/productops.md`): o dossiê do squad, o
  desenho dele (`one_page_desenho_ver`), os OKRs, as apostas e os sinais vêm de lá.
- **Sem a chave:** a versão anterior e o destino estão em
  `${CLAUDE_PLUGIN_ROOT}/skills/one-page-guia-do-paciente/referencia/caminho-local.md`.
- **Linear e Amplitude, recomendados:** movimento pelo Linear (`contexto/linear.md`,
  com a triagem em `.gdp-one-page/triagem.json`) e leituras pelo Amplitude. Sem eles, o
  dado vem da pessoa, como diz `conectores.md`.

## SAÍDAS

- **Com a chave:** `publicar.mjs` do método, rascunho e depois versão, no squad
  escolhido. Publicada a versão, ofereça o link público (`link_publico_ver`, e
  `link_publico_definir` só com confirmação). **A URL que circula é a do link
  público**, `<base>/p/<token>`, nunca a de preview.
- **Sem a chave:** o motor do Guia renderiza e o artifact do Claude publica, como
  descreve `referencia/caminho-local.md`. É o destino da etapa `publicar` do método,
  não um fluxo à parte.

## DESVIOS

- **Registro interno, não linguagem de paciente.** O de-para do `perfil.md` vale para o
  que o paciente lê. Aqui "Farmácia Popular", "PBM", "PSP" e "LME" são os nomes certos.
- **Contexto de saúde.** Número sobre preço, cobertura ou disponibilidade de medicamento
  leva fonte e ressalva, e nada soa como orientação de tratamento.
- **A unidade publicada é a do produto.** Curadoria se publica em protocolo, não em
  contagem de medicamentos, e você não converte uma na outra.
- **Célula de roadmap.** Uma iniciativa por célula, texto curto, sem "concluído".
- **Farol de quatro níveis**, julgamento de quem conduz e dito como tal: no prazo,
  atenção, risco e parado.
- **Cor.** Quem cuida é o tema; não escreva cor no HTML.

## DELEGAÇÃO

Carregue a skill `rumbo-one-page` e siga a condução dela: o modo e o mapa de etapas pelo
`estado.mjs` dela, uma etapa por mensagem, com as ENTRADAS, SAÍDAS e DESVIOS acima como
binding. Onde o método conflitar com este arquivo, **este arquivo vence**. A condução e
a régua são do método.
