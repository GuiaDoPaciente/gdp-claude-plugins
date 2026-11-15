---
name: consolida-guia-do-paciente
description: >-
  Conduz a consolidação do cérebro do Guia do Paciente: roda a leitura dos relatos
  novos, mostra o que cada proposta muda nas notas, discute, ajusta e registra a decisão
  de quem ratifica. Use quando disserem "consolida", "o que tem para confirmar",
  "confirmações do cérebro", "revisar as propostas", "aprova essa proposta", "atualiza o
  cérebro com o que registrei" ou "fecha a semana do cérebro" do Guia do Paciente ou do GDP.
---

# consolida-guia-do-paciente

> **Onde estão os arquivos.** `${CLAUDE_PLUGIN_ROOT}` é a raiz do plugin gdp-padroes:
> a pasta que contém `contexto/`, `temas/` e `skills/`, duas acima deste SKILL.md. O
> Claude Code a define. Em outro agente (o Codex, por exemplo), troque pela raiz real
> ao ler um caminho e ao rodar um comando, ou defina a variável no mesmo comando:
> `CLAUDE_PLUGIN_ROOT=<raiz> node ...`. Os arquivos do método são do `rumbo-core`, e a
> skill dele os resolve pela raiz dele.

Binding. **Antes de tudo**, confira se a skill `rumbo-consolida` está entre as suas, com
ou sem o prefixo `rumbo-core:`. Se não estiver, pare e diga: falta o plugin
`rumbo-core@rumbo`, ou ele está numa versão anterior à 0.17, que não tem a ratificação.
Atualizar: `/plugin marketplace update rumbo`. Sem o método não há condução nem régua.

Leia `${CLAUDE_PLUGIN_ROOT}/contexto/perfil.md`, `${CLAUDE_PLUGIN_ROOT}/contexto/productops.md`
e `${CLAUDE_PLUGIN_ROOT}/contexto/cerebro.md`.

## ENTRADAS

- **O que espera decisão:** `cerebro_propostas`. Admin vê todas; o líder vê as das notas
  do squad dele.
- **O que ainda não foi lido:** `episodios_listar` com `pendentes: true`.
- **A nota como está hoje:** `cerebro_ler` com o slug, para responder pergunta sobre o
  antes. Os documentos que sustentam a nota vêm de `cerebro_contexto` com o `squad`.
- **Quem decide:** admin da empresa, ou o líder do squad nas notas dele. Criar nota e
  dispensar relato é só de admin.

## SAÍDAS

- **Rodar a leitura:** `cerebro_consolidar`, só admin e só com o ok da pessoa. Há também
  um run diário que faz o mesmo; rodar à mão é para não esperar.
- **Ajustar:** `cerebro_proposta_ajustar`, mostrando de novo como ficou.
- **Decidir:** `cerebro_proposta_decidir`, uma proposta por vez, só com a decisão dita
  nesta conversa. Recusa leva o motivo.
- **Em conflito** (`em_conflito: true`): recuse sem motivo. Isso devolve os relatos à fila
  sem registrar recusa, e a proposta volta na próxima leitura.
- **O que foi decidido aparece** em `/empresas/guiadopaciente/cerebro`, na nota, com a
  versão nova e os episódios de origem.

## DESVIOS

- **Cérebro novo cria nota.** A casa começou agora: as primeiras propostas serão de criar
  nota. Antes de aprovar, confira o tipo (projeto tem objetivo, prazo e dono; sem isso é
  área ou recurso), o slug e a que squad ela se liga.
- **Dado de paciente.** Proposta que traz dado que identifica um paciente não se aprova:
  ajuste para tirar, ou recuse com esse motivo.
- **Contexto de saúde.** Proposta que soa como orientação de tratamento, ou que afirma
  preço, cobertura ou disponibilidade sem fonte e data, se ajusta antes de aprovar.
- **`[a confirmar]` e `[leitura]` continuam na nota** até um relato confirmar o fato, ou
  quem responde pelo projeto dizer aqui que confirma.
- **Prioridade é declarada por gente.** Proposta que reordena prioridade por volume de
  relatos se recusa, com esse motivo.
- **Dispensa não é descarte de assunto.** Antes de aceitar uma dispensa, confira se o
  relato não tem uma data, um número ou uma decisão que a leitura deixou passar.

## DELEGAÇÃO

Carregue a skill `rumbo-consolida` e siga a condução dela, uma etapa por mensagem, com
as ENTRADAS, SAÍDAS e DESVIOS acima como binding. Onde o método conflitar com este
arquivo, **este arquivo vence**. A condução e a régua são do método.
