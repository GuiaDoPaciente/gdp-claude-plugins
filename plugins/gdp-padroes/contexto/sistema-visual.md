# Sistema visual e gramática de layout · Guia do Paciente

Extraído do XML de `Guia do Paciente PPT Presentation.pptx` (18 slides, maio/2026),
um **template institucional**: fora capa, contato e fecho, todo o texto é lorem ipsum.
O que existe aqui é gramática de layout e identidade, não conteúdo.

> **Não renderizei este arquivo.** Não há LibreOffice nesta máquina. Toda medida abaixo
> vem da leitura do XML, não de inspeção visual. Confira no primeiro uso.
>
> **A paleta do template é anterior ao brand book.** Para deck e material de marca, use
> o KV do brand book, logo abaixo. Para interface e documento de produto, os tokens do
> repositório, na seção seguinte.

## KV do brand book (abril/2026)

Fonte: `Brand Guideline - Guia do Paciente.pdf`, 20 páginas, Grupo de Mídia Brasil,
abril/2026, lido do vetor do PDF (fontes embutidas e fills). O site no ar segue este KV.
**É a autoridade para deck, peça de marca e qualquer material que imite o site.**

### Tipografia: três fontes, três papéis

| Fonte | Papel no brand book | Uso |
|---|---|---|
| **GC Quark** (Glyphonic, licença comercial) | Display. Capa "Brand Guideline", palavras gigantes vazadas ("valores", "cores", "filosofia", "tom de voz"), "Obrigado.", numeração de página | A voz mais forte da marca. Nunca em parágrafo |
| **Inter Tight**, 7 pesos | Texto de corpo e títulos de conteúdo | Títulos do site em Light/Medium com trecho em SemiBold e lima; corpo Regular |
| **Playfair Display** SemiBold | Headline editorial | Pontual: "Veja como funciona:" no site. Um ou dois momentos por peça |

O wordmark "paciente" é desenho próprio, não fonte: use sempre o arquivo do logo.

### Paletas

Navy `#171B33` é a base escura comum a todas. Cada família tem quatro cores mais branco:

| Família | Cores | Página |
|---|---|---|
| Verde | `#014B24` `#078136` `#50AE3B` `#C8D400` | 9 |
| Quente | `#F8B637` `#DB7C26` `#D95729` `#C33026` | 11 |
| Azul | `#14152A` `#24366F` `#2F62AC` `#A1C518` `#CDCCCC` | 13 |
| Multicor | `#1A8D56` `#4BA04F` `#067571` `#1A5786` `#1E3666` `#5A296F` `#9F2D5E` `#E45811` `#EF8022` `#F7EC3D` | 1, 14, 15 |

No site: lima `#9FC418` nos destaques de título, laranja `#EF8022` no botão, fundo
`#F5F4F2`, cartões brancos de canto bem arredondado e etiqueta em pílula vazada.

"A cor não é regra, é expressão" (pág. 6): a marca troca de família conforme a peça,
mas uma peça (ou um slide) fica numa família só.

### Apresentações (nov/2026)

Direção aprovada nas apresentações finais, que vale para todo deck: fundo texturizado e
nunca chapado (navy para petróleo, laranja em degradê, claro cinza-azulado), navy, laranja
e lima como cores-chave, mosaico só grande, inteiro e sangrando pela borda, nunca pequeno.
Os arquivos e a trava estão em `skills/deck-guia-do-paciente/`.

### Mosaico

O device central. **Não é um padrão a recriar: são duas composições fixas**, e qualquer
peça usa uma delas, inteira ou recortada, nunca uma versão redesenhada. As formas cruzam
células (meio círculo de duas células, quarto de círculo 2×2, a "ponta" branca entre dois
quartos), e um sorteio por célula não reproduz isso.

| Composição | Versões de cor | Páginas |
|---|---|---|
| Capa | multicor, navy (preto `#1D1D1B` na pág. 20) | 1, 20 |
| Cores | verde, quente, azul, multicor | 8, 10, 12, 14 |

Ambas têm 842 pt de largura e 3 linhas de 121,6 pt. O brand book mostra 2,5 linhas e
cobre o resto com a faixa da página. Os vetores extraídos estão em
`skills/deck-guia-do-paciente/assets/mosaicos/`.

### Outros recursos

- **Foto com um canto grande arredondado** (pág. 2, 7), o resto reto.
- **Cartões de vidro**: camadas translúcidas da família de cor sobre foto, com o logo
  e o texto no cartão da frente (págs. 9 a 15).
- **Tom de voz** (pág. 7): humano e empático, claro e objetivo, confiável e
  transparente, acessível e inclusivo, seguro e orientador.

### Variáveis das peças aprovadas (campanha out/2026)

Três posts e dois e-mails aprovados, todos na linha "Tem receita na mão": eles ampliam o
KV sem contrariar o brand book. Cores medidas nas peças: verde-escuro `#004B24` no título
sobre branco, lima `#9FC418` no apoio e nos painéis, laranja `#E55811` e `#EE8021`, roxo
`#5B296E` nas barras de benefício, cinza `#EEF0F2` no fundo da faixa de mosaico.
Recursos novos: título Light com trechos em Bold, painel de cor com foto dentro, frase
gigante minúscula em ExtraBold, passos com número em círculo vazado, pílula lima de
ação, barras roxas com ícone, linhas de construção da grade, logo com ".com.br", cartão
de QR. O mosaico roxo+laranja (com listras, anel e arco em faixas) é composição própria
das peças, reconstruída em `skills/deck-guia-do-paciente/scripts/mosaicos_aprovados.py`.

### Divergência em aberto

Os tokens de produto abaixo põem o verde-escuro `#004b24` como cor de autoridade; o
brand book e o site põem o navy `#171B33`. As peças aprovadas usam os dois: verde no
título sobre branco, navy nos passos e no texto de interface. Release notes e one page seguem os tokens;
o deck segue o brand book. **Aberto:** se os tokens do repositório vão migrar.

## A identidade de produto (tokens do repositório)

A fonte de verdade é o `@theme` em
`apps/web/guia_do_paciente/assets/css/app.css`, no repositório, e a skill
`patient-design-system` v5.0 que a documenta. Valem para interface e documento de
produto; para material de marca, ver o KV do brand book acima.

| Papel | Cor | Token |
|---|---|---|
| Autoridade, texto, contorno | `#004b24` verde-escuro | `--color-brand-green` |
| Ação de conversão | `#db6e00` laranja | `--color-brand-orange` |
| Destaque pontual | `#9fc418` lima | `--color-brand-lime` |
| Aviso | `#c58700` âmbar | `--color-brand-amber` |
| Fundo de app | `#f7f7f5` | sem token |
| Texto neutro | `#202020` | sem token |
| Auxiliar | `#6b6b6b` | sem token, e **nunca** `#808080` |

Tipografia: **Inter Tight** para corpo, título e interface. **Playfair Display** para
display editorial pontual. Tracking: corpo `-0.01em`, títulos `-0.03em`.

### Restrições de contraste que decidem o layout

Medidas na auditoria 0007 do repositório. Não são preferência:

- **Lima sobre branco dá 2,02:1 e reprova.** Lima só passa sobre verde-escuro (5,11:1).
- **Laranja como texto dá 3,14:1 e reprova.** Laranja é reservado a ação de conversão.
  Documento de leitura não tem ação, então não usa laranja.
- Verde-escuro sobre branco dá 10,34:1 e passa folgado.
- Opacidade em texto tem piso `/70`. `/50` e `/60` reprovam.

Consequência prática: em peça de fundo claro, o destaque de marca **exige uma superfície
escura** para existir. É por isso que o bloco de manchete do PDF de release notes é
verde-escuro, e não um fundo claro com texto lima.

## O símbolo

O logo é um quadrado dividido em três peças com cantos arredondados. Vetor autoritativo
em `priv/static/images/home/logo-symbol.svg` do repositório, em lima. Cópia com
`currentColor` em `assets/logo-simbolo.svg` deste plugin, que serve em verde-escuro sobre
branco e em lima sobre verde-escuro.

Quando a marca aparecer como texto, **"Guia" em peso forte e "do Paciente" em regular**,
leitura contínua.

## Correção sobre a moldura

Uma versão anterior deste arquivo afirmava que a forma `Retângulo: Único Canto
Arredondado` presente no fundo de todo slide era o símbolo do logo virado moldura, e o
tratava como o elemento de marca mais importante do template.

**Está errado.** A forma tem `<a:gd name="adj" fmla="val 0"/>`, ou seja, raio zero: ela
renderiza como retângulo comum. É resquício de edição, não device de marca. O elemento
reconhecível é o símbolo, acima.

## Geometria do template (permanece válida)

## Tipografia: três níveis, e a inversão

| Nível | Corpo | Altura da caixa | Uso |
|---|---|---|---|
| Título de página | 60 pt | 1,01 pol | O título do slide |
| Título de bloco | 28 pt | 0,47 pol | Título dentro de um bloco de conteúdo |
| Sub-título (kicker) | 16 pt | 0,24 a 0,27 pol | **Acima** do título |
| Corpo | 12 pt | variável | Texto corrido |

**O sub-título fica acima do título, não abaixo.** É a regra mais fácil de errar do
deck inteiro, porque contraria o hábito. Confirmado em 13 dos 18 slides, sempre no
mesmo `x` do título, com o topo do sub cerca de 0,28 a 0,34 pol acima do topo do título.

Números de destaque saem em 40, 66 e até 123 pt.

## Grid

- **Margem esquerda canônica: 0,65 pol.** Sobe para 1,26 a 1,43 quando o conteúdo está
  dentro de uma moldura interna, e para 7,48 a 7,60 na coluna direita dos layouts de
  duas colunas.
- **Divisão de duas colunas:** painel direito começa em `x = 7,30`, largura `6,03`.
- **Coluna de imagem full-height** à esquerda: `x = 0`, largura ≈ `4,48`, altura `7,5`.
- **Numeração:** grupo de `0,45 × 0,45` em `x = 12,60`, `y = 6,79`, em roxo. Idêntico em
  todos os slides.

## Componentes recorrentes

**Lista de tópicos com ícone.** Ícone em retângulo arredondado de `0,57 × 0,57` em
`x = 8,05`; título do tópico e corpo alinhados em `x = 8,91`. Passo vertical de
`2,07 pol` entre tópicos (`y` = 1,05 · 3,13 · 5,20). Três tópicos por painel.

**Escada de barras.** Quatro barras de largura `2,17`, encostadas, começando em
`x = 4,68`, com **base alinhada ao rodapé** (`y + h = 7,50` em todas) e alturas
crescentes: 2,49 · 4,56 · 6,30 · 7,50. Numeradas 01 a 04 dentro da barra.

**Bullets.** Círculo de `0,14 pol` em `x = 0,65`, texto em `x = 0,97`, passo `0,38`.

**Faixa de logotipos.** Cinco caixas "Logotipo" lado a lado, para parceiros.

## As 18 páginas

| # | Função | Marca característica |
|---|---|---|
| 1 | Capa | Fundo roxo, wordmark branco, tagline, mês/ano |
| 2 | Introdução | Bloco de cor à direita, texto longo |
| 3 | Quem somos | Título quebrado em duas linhas ("Quem" / "Somos") |
| 4 | Conteúdo, imagem à esquerda | Coluna de imagem full-height + texto à direita |
| 5 | Conteúdo, texto pleno | Título no terço inferior |
| 6 | Conteúdo, dois destaques | Bloco laranja + imagem com cantos diagonais |
| 7 | Pessoa | Nome em duas linhas, painel escuro |
| 8 | Conteúdo, duas colunas | |
| 9 | Conteúdo, título duplo | Título de página + título de bloco |
| 10 | Citação | Aspa tipográfica grande, CTA de website |
| 11 | Três tópicos com ícone | Painel escuro `171A32` à direita |
| 12 | Infográfico, dois blocos | Blocos laranja e vermelho lado a lado |
| 13 | Infográfico, imagem | Bloco magenta + imagem de cantos diagonais |
| 14 | Parceiros | Faixa de cinco logotipos, bloco escuro |
| 15 | Infográfico, escada | Quatro barras crescentes + bullets à esquerda |
| 16 | Infográfico, três colunas | Colunas de alturas diferentes, azuis e escuro |
| 17 | Fale conosco | Canais, contato, endereço em três linhas rotuladas |
| 18 | Fecho | Fundo roxo, "Obrigado.", domínio |

Arco padrão: **capa → introdução → quem somos → conteúdo → tópicos → infográficos →
parceiros → contato → fecho.** É deck institucional, de apresentação da empresa. Para
deck de decisão, a arquitetura é a de `metodo/deck.md`, e aí só a identidade se aproveita.

## O que este template não tem

Duas ausências que importam, porque o método do `rumbo-core` as exige:

- **Nenhuma linha de fonte.** Não há espaço previsto para origem, recorte e ressalva de
  número. Se o deck levar dado, esse espaço precisa ser criado.
- **Nenhuma etiqueta de quadro.** Os slides de infográfico não têm numeração de quadro.

Ambos são de `_principios.md` e de `deck.md`, e o template não os contempla. Resolva
antes de usar o template para material com número, não depois.
