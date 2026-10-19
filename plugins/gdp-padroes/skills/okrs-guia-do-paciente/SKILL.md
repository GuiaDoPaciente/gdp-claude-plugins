---
name: okrs-guia-do-paciente
description: >-
  Cria, edita e acompanha os OKRs do Guia do Paciente e dos squads dele, uma
  conversa por etapa, e grava no ProductOps quando há chave. Use quando pedirem
  criar ou revisar OKR, "o KR está bom?", mudar o status de um objetivo, os OKRs
  de um squad ou o fechamento do trimestre do Guia do Paciente ou do GDP.
---

# okrs-guia-do-paciente

> **Onde estão os arquivos.** `${CLAUDE_PLUGIN_ROOT}` é a raiz do plugin gdp-padroes:
> a pasta que contém `contexto/`, `temas/` e `skills/`, duas acima deste SKILL.md. O
> Claude Code a define. Em outro agente (o Codex, por exemplo), troque pela raiz real
> ao ler um caminho e ao rodar um comando, ou defina a variável no mesmo comando:
> `CLAUDE_PLUGIN_ROOT=<raiz> node ...`. Os arquivos do método são do `rumbo-core`, e a
> skill dele os resolve pela raiz dele.

Binding. **Antes de tudo**, confira se a skill `rumbo-okrs` está entre as suas, com ou sem o
prefixo `rumbo-core:`. Se não estiver, pare e diga: falta o plugin `rumbo-core@rumbo`,
ou ele está numa versão anterior à 0.12, que não tinha esta skill. Instalar:
`/plugin marketplace add Rumbo-Builders/product-skills` e `/plugin install rumbo-core@rumbo`.
Atualizar: `/plugin marketplace update rumbo`. Sem o método não há condução nem régua.

Leia `${CLAUDE_PLUGIN_ROOT}/contexto/perfil.md`, `${CLAUDE_PLUGIN_ROOT}/contexto/productops.md`
e `${CLAUDE_PLUGIN_ROOT}/contexto/conectores.md`.

## ENTRADAS

- **Casa** `guiadopaciente`: é o `--time` do estado. Squad, dono e ciclo vêm do
  ProductOps (`squads_listar`, `pessoas_buscar`, `ciclo_ativo`); nada disso mora aqui.
- **A estratégia publicada**, para conferir cada item contra a cascata.

## SAÍDAS

- **Com a chave:** o módulo do ProductOps, com rascunho mostrado e confirmação
  explícita antes de cada gravação.
- **Sem a chave:** rascunhos em `.rumbo/`, levados para a próxima revisão da
  estratégia, como o método descreve.

## DESVIOS

- **Ligação com aposta é a da casa**, em `productops.md`: um objetivo aponta para no
  máximo uma aposta, e o que mede várias vira pai.
- **Leitura de KR com origem.** Pelo Amplitude quando ligado, ou pela pessoa, com
  `fonte: "manual"`. KR numérico sem meta fica fora até ter número.
- **Status com motivo**, em até 280 caracteres, na voz de quem decidiu.

## DELEGAÇÃO

Carregue a skill `rumbo-okrs` e siga a condução dela: o modo e o mapa de etapas pelo
`estado.mjs` dela, com `--time guiadopaciente`, uma etapa por mensagem, com as
ENTRADAS, SAÍDAS e DESVIOS acima como binding. Onde o método conflitar com este
arquivo, **este arquivo vence**. A condução e a régua são do método.
