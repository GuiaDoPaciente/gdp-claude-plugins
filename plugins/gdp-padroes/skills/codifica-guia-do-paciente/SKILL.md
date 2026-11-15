---
name: codifica-guia-do-paciente
description: >-
  Registra no cérebro do Guia do Paciente o relato de uma reunião, 1:1, análise ou
  decisão de produto, como episódio do squad certo. Use quando disserem "codifica",
  "captura", "registra isso", "anota aí", "guarda essa reunião", ou quando colarem notas
  ou a transcrição de uma conversa sobre o Guia do Paciente ou o GDP pedindo para
  guardar. Não responde pergunta nem atualiza nota: só registra o relato.
---

# codifica-guia-do-paciente

> **Onde estão os arquivos.** `${CLAUDE_PLUGIN_ROOT}` é a raiz do plugin gdp-padroes:
> a pasta que contém `contexto/`, `temas/` e `skills/`, duas acima deste SKILL.md. O
> Claude Code a define. Em outro agente (o Codex, por exemplo), troque pela raiz real
> ao ler um caminho e ao rodar um comando, ou defina a variável no mesmo comando:
> `CLAUDE_PLUGIN_ROOT=<raiz> node ...`. Os arquivos do método são do `rumbo-core`, e a
> skill dele os resolve pela raiz dele.

Binding. **Antes de tudo**, confira se a skill `rumbo-codifica` está entre as suas, com
ou sem o prefixo `rumbo-core:`. Se não estiver, pare e diga: falta o plugin
`rumbo-core@rumbo`, ou ele está numa versão anterior à 0.16, que não tem a captura.
Atualizar: `/plugin marketplace update rumbo`. Sem o método não há condução nem régua.

Leia `${CLAUDE_PLUGIN_ROOT}/contexto/perfil.md`, `${CLAUDE_PLUGIN_ROOT}/contexto/productops.md`
e `${CLAUDE_PLUGIN_ROOT}/contexto/cerebro.md`, seções "Como o cérebro aprende" e "O que não
entra no cérebro".

## ENTRADAS

- **O relato**, como a pessoa trouxer: notas, transcrição ou fala.
- **De quem é:** o squad vem de `squads_listar`. Relato que é da casa inteira fica sem
  squad. Não dá para saber: pergunte.
- **Os nomes canônicos:** `cerebro_entidades`. Troque a grafia errada pela canônica e
  diga na prévia o que trocou. Nome que não está na lista entra como veio, e você avisa.
- **A que se liga:** se o relato tocar uma aposta ou um objetivo, os ids vêm de
  `apostas_listar` e `okrs_listar` do squad. Só ligue o que a pessoa confirmar.

## SAÍDAS

- **Com a chave e o escopo `cerebro`:** `episodio_registrar`, uma vez, depois do ok
  explícito à prévia. Um relato com dois encontros são dois episódios.
- **Sem o escopo:** entregue o episódio em texto, pronto para colar, e diga com todas as
  letras que nada foi gravado e como ligar (`contexto/cerebro.md`).
- **Nada além do episódio.** A skill não escreve em nota, não cria aposta nem OKR e não
  roda a consolidação. No fim, diga que o cérebro só muda quando a consolidação propuser
  e alguém confirmar.

## DESVIOS

- **Dado de paciente não entra.** Nome, contato, condição de saúde, receita ou laudo de
  um paciente saem do relato antes da prévia. Se o relato é sobre um caso, registre o
  aprendizado de produto e deixe a pessoa de fora. Avise o que tirou.
- **Contexto de saúde.** Número sobre preço, cobertura ou disponibilidade de medicamento
  entra com a fonte e a data de quem disse. Nada vira orientação de tratamento.
- **Registro interno, não linguagem de paciente:** "Farmácia Popular", "PBM", "PSP" e
  "LME" são os nomes certos aqui.
- **Pessoas por papel**, sem juízo. Avaliação de pessoa não entra; se a fala trouxer
  uma, deixe de fora e avise.
- **Parceiro e contrato em negociação** entram como em negociação, nunca como fechado.
- **Engano se desfaz com `episodio_descartar`**, antes de consolidar. Episódio que já
  sustenta uma proposta não sai: recusa-se a proposta primeiro.

## DELEGAÇÃO

Carregue a skill `rumbo-codifica` e siga a condução dela, com as ENTRADAS, SAÍDAS e
DESVIOS acima como binding. Onde o método conflitar com este arquivo,
**este arquivo vence**. A condução e a régua são do método.
