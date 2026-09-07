# Sistema visual e gramática de layout · Guia do Paciente

Extraído do XML de `Guia do Paciente PPT Presentation.pptx` (18 slides, maio/2026),
um **template institucional**: fora capa, contato e fecho, todo o texto é lorem ipsum.
O que existe aqui é gramática de layout e identidade, não conteúdo.

> **Não renderizei este arquivo.** Não há LibreOffice nesta máquina. Toda medida abaixo
> vem da leitura do XML, não de inspeção visual. Confira no primeiro uso.
>
> **A paleta do template é legado.** Use a identidade vigente, logo abaixo.

## A identidade vigente não é a do template

A fonte de verdade é o `@theme` em
`apps/web/guia_do_paciente/assets/css/app.css`, no repositório, e a skill
`patient-design-system` v5.0 que a documenta. **O PPT institucional está no navy
legado**, que o rebrand substituiu.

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
