---
name: estrategia-guia-do-paciente
description: >-
  Conduz e publica a estratégia do Guia do Paciente (cascata Playing to Win,
  apostas, OKRs e premissas) na origem ProductOps. Use quando pedirem a estratégia
  do Guia do Paciente ou do GDP, revisar a cascata, o conselho de estratégia,
  "o que mudou na estratégia", as apostas do produto, ou atualizar a estratégia
  publicada no ProductOps.
---

# estrategia-guia-do-paciente

Binding. Método no `rumbo-core`, skill `rumbo-estrategia`. Leia antes
`${CLAUDE_PLUGIN_ROOT}/contexto/perfil.md` e, com as tools do ProductOps na sessão,
`${CLAUDE_PLUGIN_ROOT}/contexto/productops.md`, que traz os squads, as pessoas e a régua
do RICE das apostas.

## ENTRADAS

- **Casa** `guiadopaciente`, sem hífens: é o `time` do envelope e o slug da empresa na origem. O squad do one page e do roadmap do produto é `tech` (era `guia` até 16/10/2026).
- **A versão anterior**, da origem. `base.mjs --time guiadopaciente` sem `--de`
  busca a última publicada e grava `.rumbo/anterior-estrategia.json`. Sem nada
  publicado lá, é nascimento (`--branco`), e o script diz.
- **Fontes**: as reuniões de estratégia do Juliano com o Guia, datadas, e o one page do
  Guia (artifact `One Page Guia do Paciente`) para as leituras dos KRs.

## SAÍDAS

- **Origem ProductOps.** Ambiente: `RUMBO_ORIGEM=productops`, com
  `RUMBO_ONEPAGE_API_PRODUCTOPS` e `RUMBO_ONEPAGE_TOKEN_PRODUCTOPS` já exportados.
  Antes de qualquer passo, `node ${CLAUDE_PLUGIN_ROOT}/scripts/origem.mjs --mostrar`
  (do `rumbo-core`) precisa imprimir `origem: productops`. Se imprimir outra coisa, pare:
  publicar na origem errada é publicar na casa errada.
- Publicação em duas etapas pelo `publicar.mjs` da skill: `--rascunho`, conferir na URL
  devolvida, e só então `--publicar`. A página fica em
  `/empresas/guiadopaciente/artefatos/estrategia` da origem.
- **Sem a chave no ambiente**, o destino é a página renderizada (`render.mjs`), como o
  método descreve: nada muda no fluxo.

## DESVIOS

- **Registro interno.** Vale o mesmo do one page: "Farmácia Popular", "PBM", "PSP" e
  "LME" são os nomes certos; o de-para do `perfil.md` é para o que o paciente lê.
- **Contexto de saúde.** Número sobre preço, cobertura ou disponibilidade de
  medicamento leva fonte e ressalva, e nada soa como orientação de tratamento.
- **Escalada por nome.** A origem resolve pessoas por `/api/product-artifacts/pessoas`;
  se o nome não estiver lá, `escala_para` leva o nome, e a comunicação é manual.

## DELEGAÇÃO

Carregue a skill `rumbo-estrategia` e execute o fluxo dela com as ENTRADAS, SAÍDAS e
DESVIOS acima. Onde o método conflitar com este arquivo, **este arquivo vence**. Se a
skill não existir, **pare e diga**: falta o plugin `rumbo-core@rumbo`.
