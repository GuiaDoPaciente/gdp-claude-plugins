# Plugins do Guia do Paciente

Marketplace de plugins do Claude Code (e do Codex) para o Guia do Paciente.
Repositório privado da organização: **o que é específico daqui mora aqui, e só aqui.**

## O que tem

**`gdp-padroes`**: o sistema visual da marca, o contexto da casa (tom, vocabulário,
régua do RICE, conectores) e oito skills derivadas:

| Skill | O que faz | Método no `rumbo-core` |
|---|---|---|
| `one-page-guia-do-paciente` | One page e roadmap de um squad | `rumbo-one-page` |
| `estrategia-guia-do-paciente` | A cascata de estratégia, revisão por revisão | `rumbo-estrategia` |
| `apostas-guia-do-paciente` | Criar, editar e acompanhar apostas | `rumbo-apostas` |
| `okrs-guia-do-paciente` | Criar, editar e acompanhar OKRs | `rumbo-okrs` |
| `release-notes-guia-do-paciente` | As novidades da semana em PDF | `rumbo-release-notes` |
| `deck-guia-do-paciente` | Decks no KV do brand book | `rumbo-deck` |
| `codifica-guia-do-paciente` | Registrar no cérebro o relato de uma reunião, 1:1, análise ou decisão | `rumbo-codifica` |
| `consolida-guia-do-paciente` | Revisar e decidir o que a consolidação propõe mudar no cérebro | `rumbo-consolida` |

As skills daqui **delegam** para o método: trazem o que é do Guia do Paciente e deixam
o `rumbo-core` conduzir a conversa, etapa por etapa, e aplicar a régua.

## Como instalar

**Claude Code.** Os dois marketplaces, e um plugin só, que puxa o `rumbo-core` sozinho:

```
/plugin marketplace add GuiaDoPaciente/gdp-claude-plugins
/plugin marketplace add Rumbo-Builders/product-skills
/plugin install gdp-padroes@gdp
```

O `gdp-padroes` declara o `rumbo-core@rumbo` como dependência. Sem o marketplace `rumbo`
adicionado, a instalação avisa e o plugin não carrega até ele entrar, em vez de rodar sem
o método.

**Codex.** Lá não há dependência entre plugins, então são dois:

```
codex plugin marketplace add GuiaDoPaciente/gdp-claude-plugins
codex plugin marketplace add Rumbo-Builders/product-skills
codex plugin add gdp-padroes@gdp
codex plugin add rumbo-core@rumbo
```

**Para o time inteiro**, no claude.ai: um Owner, em Organization settings > Plugins &
skills, marca o `gdp-padroes` **e** o `rumbo-core` como Required. Os dois, porque a
dependência sozinha não basta nesse canal.

**Para atualizar:** `/plugin marketplace update gdp` e `/plugin marketplace update rumbo`,
ou ligue a atualização automática dos dois em `/plugin` > Marketplaces.
A chave de cada pessoa precisa do escopo Cérebro para ler o cérebro e registrar episódios
(ver [`contexto/productops.md`](plugins/gdp-padroes/contexto/productops.md)).

## Com e sem o ProductOps

A chave do ProductOps decide o destino. Sem ela, tudo continua funcionando no caminho
local.

| | Sem a chave | Com a chave |
|---|---|---|
| One page | Artifact do Claude | ProductOps, no squad escolhido |
| Estratégia | Página local | ProductOps |
| Apostas e OKRs | Rascunhos locais | O módulo do ProductOps |
| URL que circula | A do artifact | O link público, `<base>/p/<token>` |

Para ligar, crie a chave no ProductOps (Configuração > Chaves de API, com os escopos
`artefatos`, `apostas`, `okrs` e `insights`) e deixe no ambiente:

```bash
export RUMBO_ORIGEM=productops
export RUMBO_ONEPAGE_API_PRODUCTOPS="https://app.rumbo.builders"
export RUMBO_ONEPAGE_TOKEN_PRODUCTOPS="po_..."
```

O plugin já declara o servidor MCP `productops` com essa chave, no Claude Code e no
Codex. Sem a variável, o servidor recusa a conexão, as tools não aparecem e as skills
seguem no caminho local.

## Conectores recomendados

**Linear** completa o movimento do roadmap, e **Amplitude** completa os indicadores e
as leituras dos KRs. Os dois são recomendados, e nenhum é obrigatório: sem eles, a skill
pergunta o dado, e quem disser que não precisa não é perguntado de novo. Como ligar, em
`plugins/gdp-padroes/contexto/conectores.md`.

## O que fica na sua máquina

Squad, desenho do one page, abas próprias de uma geração, a URL do seu artifact e o time
do Linear de cada squad são de quem gera, não da casa. Ficam na pasta de trabalho
(`.rumbo/` e `.gdp-one-page/config.json`, fora do git) ou no ProductOps, e nunca neste
repositório. A exceção é `.gdp-one-page/triagem.json`, versionado porque guarda o que
ficou fora do roadmap e por quê, e isso não se reconstrói de nenhum outro lugar.

## A regra que sustenta a separação

O método é genérico e público. O binding é específico e privado. Um cliente nunca
lê o binding de outro, porque eles nem estão no mesmo lugar: cada um vive na
organização do seu dono.

Disso decorre uma regra dura para quem editar este repositório:

- **Nada específico do Guia do Paciente vai para o `product-skills`.** Nome de
  cliente, de pessoa, de sistema ou de ferramenta não entra lá, que é público.
- **Nenhum método genérico vem para cá.** Se a regra serve a qualquer produto,
  ela pertence ao `rumbo-core`, e trazê-la para cá cria uma segunda cópia que
  diverge em semanas. Isso vale para a condução: skill daqui não tem fluxo próprio.
- **A derivada não lê o método por caminho, ela delega por nome.** Nenhum caminho
  começando com `plugins/`, `../` ou `~/` apontando para dentro de outro plugin.
- **Os três manifestos andam juntos.** `.claude-plugin/marketplace.json`,
  `.agents/plugins/marketplace.json` e `plugins/gdp-padroes/.claude-plugin/plugin.json`,
  com o mesmo nome e a mesma versão.
- **Sem manifesto portável na raiz do plugin.** Um `plugin.json` com o schema
  `agent-plugins.org` faz o Codex ler o `mcp.json` portável, que não aceita
  `bearer_token_env_var` e descarta o cabeçalho `Authorization`: o ProductOps fica sem
  chave. O Codex lê o `.claude-plugin/plugin.json` e o `.mcp.json`, como o Claude Code.
