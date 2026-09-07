---
name: release-notes-guia-do-paciente
description: >-
  Monta o documento semanal de novidades de produto do Guia do Paciente, em PDF,
  para o time interno. Use quando pedirem release notes, novidades da semana, "o que
  mudou no Guia do Paciente", "o que saiu essa semana no GDP", ou o resumo de
  entregas do produto para contar ao time.
---

# release-notes-guia-do-paciente

Binding. Método no `rumbo-core`. Leia antes `${CLAUDE_PLUGIN_ROOT}/contexto/perfil.md`.

## ENTRADAS

- Repositório `~/Projects/guia-do-paciente`, branch `main`. Remoto
  `GuiaDoPaciente/guia-do-paciente`. Se estiver desatualizado, `git fetch` antes.
- Janela padrão: os últimos 7 dias. Confirme as datas com o usuário antes de coletar.

## SAÍDAS

- PDF em `~/Downloads/GDP-Novidades-<AAAA-MM-DD>.pdf`, mais o render de conferência.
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

Carregue a skill `rumbo-release-notes` e execute o fluxo dela com o binding acima. Onde
o método conflitar com este arquivo, **este arquivo vence**.
