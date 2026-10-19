# Conectores do Guia do Paciente

Lido por todas as skills que leem número ou movimento. Dois conectores completam os
documentos da casa sem que ninguém precise digitar o que já está registrado. **Os dois
são recomendados com força, e nenhum é obrigatório.**

| Conector | Completa | Onde entra |
|---|---|---|
| **Linear** | O movimento: o que fechou, o que trava, o que mudou de estado | One page, roadmap |
| **Amplitude** | As leituras: indicadores do produto e o realizado dos KRs | One page, OKRs, estratégia |

O ProductOps não está nesta lista porque o plugin já o declara (ver `productops.md`).

## Como saber se está ligado

Qualquer tool do conector entre as suas, com o nome puro ou com prefixo de servidor:
`list_issues` ou `mcp__linear-server__list_issues`, `query_amplitude_data` ou
`mcp__claude_ai_Amplitude__query_amplitude_data`. O nome do servidor muda de máquina
para máquina, e é a tool que diz se ele existe.

## Ausente: recomende uma vez, e aceite o não

Na primeira etapa que precisaria do dado, diga em uma frase o que o conector poupa e
como ligar, e pergunte se a pessoa quer ligar agora.

- **Linear.** Conector do Linear no claude.ai, ou
  `claude mcp add --transport http linear-server https://mcp.linear.app/mcp`. OAuth uma
  vez por máquina, pelo `/mcp`. No Codex, `codex mcp add linear-server --url
  https://mcp.linear.app/mcp`.
- **Amplitude.** Conector do Amplitude no claude.ai, ou o MCP oficial do Amplitude no
  Claude Code e no Codex. O projeto se descobre por `get_amplitude_context`: nunca
  presuma nome de evento.

**Se a pessoa disser que não precisa, siga.** O dado entra pela pessoa, com
`fonte: "manual"`, como o método já faz com todo número que não veio de sistema. Grave a
recusa em `.gdp-one-page/config.json`, na pasta de trabalho, em
`conectores.dispensados` (por exemplo `["amplitude"]`), e não pergunte de novo nas
próximas rodadas. Ligar depois é só a pessoa pedir.

**Nunca pare por falta de conector.** Documento sem Linear é documento com movimento
contado pela pessoa, não documento proibido.

## Ligado: use, e diga de onde veio

- **Linear:** a leitura segue `linear.md` (o de-para, a triagem e a janela). Ele é
  complemento, não retrato: plano futuro que não está lá não é frente inexistente.
- **Amplitude:** leitura que sai de lá entra com a origem declarada (o gráfico ou a
  consulta) e a data. Você explica o número, não produz outro: se a métrica pedida não
  existe no projeto, pergunte em vez de aproximar com outra.
