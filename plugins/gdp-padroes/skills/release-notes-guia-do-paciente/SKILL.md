---
name: release-notes-guia-do-paciente
description: >-
  Monta o documento semanal de novidades de produto do Guia do Paciente, em PDF,
  para o time interno. Use quando pedirem release notes, novidades da semana, "o que
  mudou no Guia do Paciente", "o que saiu essa semana no GDP", ou o resumo de
  entregas do produto para contar ao time.
---

# release-notes-guia-do-paciente

> **Onde estão os arquivos.** `${CLAUDE_PLUGIN_ROOT}` é a raiz do plugin gdp-padroes:
> a pasta que contém `contexto/`, `temas/` e `skills/`, duas acima deste SKILL.md. O
> Claude Code a define. Em outro agente (o Codex, por exemplo), troque pela raiz real
> ao ler um caminho e ao rodar um comando, ou defina a variável no mesmo comando:
> `CLAUDE_PLUGIN_ROOT=<raiz> node ...`. Os arquivos do método são do `rumbo-core`, e a
> skill dele os resolve pela raiz dele.

Binding. **Antes de tudo**, confira se a skill `rumbo-release-notes` está entre as suas,
com ou sem o prefixo `rumbo-core:`. Se não estiver, pare e diga: falta o plugin
`rumbo-core@rumbo`, ou ele está numa versão anterior à 0.12, que não tinha esta skill.
Instalar: `/plugin marketplace add Rumbo-Builders/product-skills` e
`/plugin install rumbo-core@rumbo`. Atualizar: `/plugin marketplace update rumbo`. Sem
o método não há condução nem régua.

Leia `${CLAUDE_PLUGIN_ROOT}/contexto/perfil.md`.

## ENTRADAS

- Repositório `GuiaDoPaciente/guia-do-paciente`, branch `main`. O clone é de quem gera:
  pergunte onde está na máquina, se não for a pasta de trabalho. Se estiver
  desatualizado, `git fetch` antes.
- Janela padrão: os últimos 7 dias. Confirme as datas com o usuário antes de coletar.

## SAÍDAS

- PDF `GDP-Novidades-<AAAA-MM-DD>.pdf` na pasta que a pessoa indicar (Downloads, se
  ela não disser), mais o render de conferência.
- Tema visual: `${CLAUDE_PLUGIN_ROOT}/temas/release-notes.css`, copiado como `tema.css`
  ao lado do HTML.

## DESVIOS

- **Público é o time todo, inclusive quem não é técnico.** Comercial, operação e
  suporte leem. A régua é: dá para contar o item a um cliente sem abrir o produto.
- **Os commits estão em inglês e o documento sai em português.** É tradução, não só
  mudança de tom. Nome de tela e de funcionalidade segue como está no produto.
- Contexto de saúde: nenhum item pode soar como orientação de tratamento, e afirmação
  sobre preço, cobertura ou disponibilidade de medicamento não vai além do que o commit
  sustenta.
- A org tem outro repositório ativo, `pharmacy-prices`. Ele está **fora** deste recorte
  por decisão. Se uma novidade de preço não aparecer, é provavelmente por isso.

## DELEGAÇÃO

Carregue a skill `rumbo-release-notes` e siga a condução dela: o mapa de etapas pelo
`estado.mjs` dela, com `--time guiadopaciente`, uma etapa por mensagem, com as ENTRADAS,
SAÍDAS e DESVIOS acima como binding. Onde o método conflitar com este arquivo, **este
arquivo vence**. A condução e a régua são do método.
