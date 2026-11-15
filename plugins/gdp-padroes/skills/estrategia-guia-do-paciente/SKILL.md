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
ou ele está numa versão anterior à 0.17, que não tem a cascata por squad, a leitura dos documentos nem o cérebro. Instalar:
`/plugin marketplace add Rumbo-Builders/product-skills` e `/plugin install rumbo-core@rumbo`.
Atualizar: `/plugin marketplace update rumbo`. Sem o método não há condução nem régua.

Leia `${CLAUDE_PLUGIN_ROOT}/contexto/perfil.md`, `${CLAUDE_PLUGIN_ROOT}/contexto/productops.md`
e `${CLAUDE_PLUGIN_ROOT}/contexto/conectores.md`. Leia também
`${CLAUDE_PLUGIN_ROOT}/contexto/cerebro.md`: o **cérebro** da casa mora no ProductOps e se lê
pelas tools `cerebro_*`, com a fonte citada. Chave sem o escopo `cerebro`, ou cérebro
ainda vazio, não é para parar: diga isso e siga.

## ENTRADAS

- **Casa** `guiadopaciente`, sem hífens: é o `time` do estado e do envelope, e o slug
  da empresa no ProductOps.
- **Com a chave:** a versão anterior, as propostas aceitas, as anotações abertas e a
  análise da IA vêm do ProductOps (`estrategia_contexto`, `estrategia_analise`).
  Apostas e OKRs do ciclo vêm do módulo e não entram no envelope.
- **Sem a chave:** a versão anterior vem da página publicada, como o método descreve.
- **De quem é a cascata:** a da casa, ou a de um squad com cascata própria
  (`cascata_propria` em `squads_listar`). Squad sem ela dá erro: pare e diga.
- **Fontes:** o que quem conduz trouxer, datado (reuniões, atas, notas), **mais o
  cérebro e os documentos**. Comece por `cerebro_contexto` (com o `squad`, na cascata de
  um squad): as notas dão decisões tomadas, decisões em aberto e riscos, e os documentos
  vêm na ordem do que as sustenta. Leia com `documento_ler` os marcados em `sustenta` e
  cite nota e seção, ou título e data. Leituras dos KRs pelo Amplitude quando ligado, ou
  pela pessoa.
- **Apêndice com fontes:** ao gravar um apêndice, declare em `fontes` o que leu. Se a
  resposta trouxer `documentos_nao_lidos` ou `notas_nao_lidas`, leia-os e edite o
  apêndice antes de dar por pronto.
- **Quem senta no conselho** se pergunta a cada revisão; não mora aqui.

## SAÍDAS

- **Com a chave:** `origem.mjs --mostrar` do método precisa dizer `origem: productops`
  antes de qualquer publicação. Se disser outra coisa, pare: publicar na origem errada
  é publicar na casa errada. Rascunho, análise da IA sobre ele, e só então versão. A
  página fica em `/empresas/guiadopaciente/artefatos/estrategia`, e a URL que circula
  é o link público, criado só com confirmação.
- **Sem a chave:** a página local do método, na mesma URL a cada versão.
- **Ninguém recebe mensagem ao publicar.** A comunicação da estratégia é manual.
- **A skill não escreve nas notas do cérebro.** No fecho da revisão, pergunte se as
  escolhas decididas entram no cérebro e, com o sim, registre o episódio pela
  `codifica-guia-do-paciente`.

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
