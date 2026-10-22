---
name: estrategia-guia-do-paciente
description: >-
  Conduz e publica a estratégia do Guia do Paciente (cascata Playing to Win,
  premissas, elo mais fraco), etapa por etapa, no ProductOps quando há chave. Use
  quando pedirem a estratégia do Guia do Paciente ou do GDP, revisar a cascata, o
  conselho de estratégia, "o que mudou na estratégia", ou atualizar a estratégia
  publicada no ProductOps.
---

# estrategia-guia-do-paciente

> **Onde estão os arquivos.** `${CLAUDE_PLUGIN_ROOT}` é a raiz do plugin gdp-padroes:
> a pasta que contém `contexto/`, `temas/` e `skills/`, duas acima deste SKILL.md. O
> Claude Code a define. Em outro agente (o Codex, por exemplo), troque pela raiz real
> ao ler um caminho e ao rodar um comando, ou defina a variável no mesmo comando:
> `CLAUDE_PLUGIN_ROOT=<raiz> node ...`. Os arquivos do método são do `rumbo-core`, e a
> skill dele os resolve pela raiz dele.

Binding. **Antes de tudo**, confira se a skill `rumbo-estrategia` está entre as suas, com ou sem o
prefixo `rumbo-core:`. Se não estiver, pare e diga: falta o plugin `rumbo-core@rumbo`,
ou ele está numa versão anterior à 0.12, que não tinha esta skill. Instalar:
`/plugin marketplace add Rumbo-Builders/product-skills` e `/plugin install rumbo-core@rumbo`.
Atualizar: `/plugin marketplace update rumbo`. Sem o método não há condução nem régua.

Leia `${CLAUDE_PLUGIN_ROOT}/contexto/perfil.md`, `${CLAUDE_PLUGIN_ROOT}/contexto/productops.md`
e `${CLAUDE_PLUGIN_ROOT}/contexto/conectores.md`.

## ENTRADAS

- **Casa** `guiadopaciente`, sem hífens: é o `time` do estado e do envelope, e o slug
  da empresa no ProductOps.
- **Com a chave:** a versão anterior, as propostas aceitas, as anotações abertas e a
  análise da IA vêm do ProductOps (`estrategia_contexto`, `estrategia_analise`).
  Apostas e OKRs do ciclo vêm do módulo e não entram no envelope.
- **Sem a chave:** a versão anterior vem da página publicada, como o método descreve.
- **Fontes:** o que quem conduz trouxer, datado (reuniões, atas, notas). Leituras dos
  KRs pelo Amplitude quando ligado, ou pela pessoa.
- **Quem senta no conselho** se pergunta a cada revisão; não mora aqui.

## SAÍDAS

- **Com a chave:** `origem.mjs --mostrar` do método precisa dizer `origem: productops`
  antes de qualquer publicação. Se disser outra coisa, pare: publicar na origem errada
  é publicar na casa errada. Rascunho, análise da IA sobre ele, e só então versão. A
  página fica em `/empresas/guiadopaciente/artefatos/estrategia`, e a URL que circula
  é o link público, criado só com confirmação.
- **Sem a chave:** a página local do método, na mesma URL a cada versão.
- **Ninguém recebe mensagem ao publicar.** A comunicação da estratégia é manual.

## DESVIOS

- **Registro interno.** "Farmácia Popular", "PBM", "PSP" e "LME" são os nomes certos; o
  de-para do `perfil.md` é para o que o paciente lê.
- **Contexto de saúde.** Número sobre preço, cobertura ou disponibilidade de medicamento
  leva fonte e ressalva, e nada soa como orientação de tratamento.
- **Escalada por nome.** Quem não existe em `pessoas_buscar` entra pelo nome no texto.

## DELEGAÇÃO

Carregue a skill `rumbo-estrategia` e siga a condução dela: o mapa de etapas pelo
`estado.mjs` dela, com `--time guiadopaciente`, uma etapa por mensagem, com as ENTRADAS,
SAÍDAS e DESVIOS acima como binding. Onde o método conflitar com este arquivo, **este
arquivo vence**. A condução e a régua são do método.
