---
name: apostas-guia-do-paciente
description: >-
  Cria, edita e acompanha as apostas do Guia do Paciente, uma conversa por
  etapa, e grava no ProductOps quando há chave. Use quando pedirem nova aposta,
  editar ou revisar uma aposta, mudar o status, o RICE de uma aposta, a revisão
  semanal das apostas ou "o que andou nas apostas" do Guia do Paciente ou do GDP.
---

# apostas-guia-do-paciente

> **Onde estão os arquivos.** `${CLAUDE_PLUGIN_ROOT}` é a raiz do plugin gdp-padroes:
> a pasta que contém `contexto/`, `temas/` e `skills/`, duas acima deste SKILL.md. O
> Claude Code a define. Em outro agente (o Codex, por exemplo), troque pela raiz real
> ao ler um caminho e ao rodar um comando, ou defina a variável no mesmo comando:
> `CLAUDE_PLUGIN_ROOT=<raiz> node ...`. Os arquivos do método são do `rumbo-core`, e a
> skill dele os resolve pela raiz dele.

Binding. **Antes de tudo**, confira se a skill `rumbo-apostas` está entre as suas, com ou sem o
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

- **A régua do RICE é a da casa**, em `productops.md`: alcance em faixa de 1 a 5 sobre
  a base de alto custo, esforço de 1 a 5 por comparação entre as apostas. O escore é do
  servidor; você explica, não calcula.
- **Relevância ordena, RICE informa.** "Impacto crítico" sobre uma aposta é relevância.
- **Execução da aposta vem do one page do squad**, não de marcos novos.

## DELEGAÇÃO

Carregue a skill `rumbo-apostas` e siga a condução dela: o modo e o mapa de etapas pelo
`estado.mjs` dela, com `--time guiadopaciente`, uma etapa por mensagem, com as
ENTRADAS, SAÍDAS e DESVIOS acima como binding. Onde o método conflitar com este
arquivo, **este arquivo vence**. A condução e a régua são do método.
