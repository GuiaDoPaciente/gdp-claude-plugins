# O Linear do Guia do Paciente

Lido pela skill de one page. Diz o que cada coisa do Linear vira no vocabulário do
método, e o que **não** vira nada.

Conector: `linear-server`, em `https://mcp.linear.app/mcp`. Autorização por OAuth, uma vez
por máquina, com `/mcp`. Sem ela a busca não acontece, e a skill deve parar e dizer isso
em vez de escrever o documento sem movimento.

## Onde as coisas ficam

Workspace `linear.app/guia-do-paciente`. Um time só: **`GUI`**. As issues aparecem como
`GUI-244` em toda a documentação do produto, e é assim que se referem a elas na conversa.

## De-para

| Linear | No método | Regra |
|---|---|---|
| Team `GUI` | O time | Único hoje. O identificador do artefato é `guia-do-paciente` |
| Initiative | Objetivo | Candidato natural a faixa do roadmap |
| Project | Entrega | É o que aparece na célula do roadmap |
| Project milestone | Marco | No modo agora, próximo e depois, é ele que carrega o critério de conclusão |
| Issue | Ocorrência | **Nunca vira item de roadmap.** Anexa em `payload.issues` |
| Cycle | Período de trabalho | Base dos indicadores automáticos, quando eles entrarem |
| Label `bug` | Trabalho reativo | |
| Priority Urgent e High | O que trava | Entra no corte detalhado mesmo fora da janela |

## O Linear é complemento, não retrato

Regra do Juliano, registrada em 07/09/2026, e ela vem antes da triagem.

**O Linear é forte no que já ficou pronto e não tem visão confiável de plano
futuro.** Boa parte do que o produto planeja vive nos decks de roadmap, e nunca
desce para cá. Duas consequências práticas:

- **Frente sem item no Linear não é frente inexistente.** Acessibilidade em
  setembro de 2026 estava a metade do caminho pelo deck e tinha duas issues em
  Todo, abertas na véspera. Ler o Linear como fonte de plano teria publicado zero.
- **Divergência entre Linear e deck se resolve por eixo.** No que é entrega, o
  Linear vence: ele registra o que fechou, com data. No que é plano, percentual e
  data alvo, o deck vence, e a leitura entra com a fonte declarada.

Alvo de projeto e de marco envelhece aqui sem ser reajustado. O marco "Buscador de
medicamentos" seguia com alvo de março cinco meses depois, com o MVP em produção.
Trate alvo vencido como sinal de que ninguém atualizou, não como atraso apurado, e
confirme antes de publicar como atraso.

## A triagem

**Estar no Linear não dá direito ao roadmap.** O Linear guarda o trabalho todo, e o
roadmap guarda o que o produto está apostando. As duas listas não são a mesma, e tratá-las
como se fossem é o caminho mais curto para um roadmap que ninguém lê.

Três destinos, e todo item tem um:

1. **Faixa.** O projeto se liga a um objetivo. Entra na célula, com a coluna de tempo.
2. **Faixa "outros".** Foi feito, é relevante, e não se liga a objetivo nenhum. Ela existe
   para isso, e um trimestre em que ela fica vazia é um trimestre em que alguém escondeu
   alguma coisa.
3. **Fora, com motivo.** Manutenção, infraestrutura de rotina, experimento abandonado. O
   motivo fica registrado, e é isso que impede a pergunta de voltar toda semana.

As issues não têm esses três destinos: elas são `anexada` ou `ignorada`. Anexada aparece
como chip na célula da faixa, na aba de roadmap, e nunca no one page.

## O cache de triagem

`.gdp-one-page/triagem.json`, no diretório de trabalho. Guarda a decisão por identificador
do Linear, com a data e o motivo.

```json
{
  "ultima_leitura_linear": "2026-09-01T00:00:00Z",
  "projetos": { "<id>": { "slug": "...", "faixa": "outros", "motivo": "...", "decidido_em": "..." } },
  "issues":   { "GUI-244": { "destino": "anexada", "faixa": "...", "motivo": "..." } }
}
```

**Identificador que já está aqui não volta para a triagem.** Só reabre quando o item muda
de estado: um projeto que fechou, uma issue que subiu para Urgent, um projeto que ganhou
initiative. É o que permite ler o Linear toda semana sem reclassificar o backlog inteiro.

**Metade dele se reconstrói, metade não.** O que entrou no roadmap está nos envelopes
publicados, dentro do artifact, e se recupera de lá. O que ficou **fora**, e o motivo de
ter ficado, não aparece em envelope nenhum: existe só aqui. É por isso que este arquivo
é versionado em git, e o resto do diretório de trabalho não é.

## A janela de leitura

Duas buscas, e não uma:

1. **O que mudou.** Filtro por `updatedAt` desde a última publicação, que o briefing
   informa. É daqui que sai o movimento do período.
2. **O que trava.** Tudo aberto em Urgent e High, sem filtro de data. Um bloqueio de três
   semanas atrás continua sendo bloqueio, e sumir da janela não o resolve.

Não busque o backlog inteiro. Ele é grande, gasta contexto que faria falta na redação, e a
parte que não mudou já foi triada.

## Aberto

- Não há nome de projeto, label nem milestone documentado em lugar nenhum do repositório
  do produto: só a chave do time e os identificadores de issue. O que existe hoje no
  Linear se descobre na primeira leitura, e o que for estável desce para cá depois.
- Ciclos: confirmar se o `GUI` usa cycle de fato antes de prometer indicador automático em
  cima deles.
