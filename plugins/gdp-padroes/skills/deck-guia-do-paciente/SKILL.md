---
name: deck-guia-do-paciente
description: >-
  Monta ou revisa apresentações do Guia do Paciente no KV do brand book (abril/2026)
  e do site: mosaicos geométricos coloridos, GC Quark, Inter Tight e Playfair Display,
  fotos de momentos reais de acesso a medicamento e telas com o print do site. Use
  quando pedirem deck, slides, apresentação ou pptx do Guia do Paciente ou do GDP,
  quando mencionarem o KV, o brand book ou o template institucional, ou quando colarem
  conteúdo pedindo para virar slide da marca.
---

# deck-guia-do-paciente

Binding. Método no `rumbo-core`. Leia antes `${CLAUDE_PLUGIN_ROOT}/contexto/perfil.md`
(tom e vocabulário) e `${CLAUDE_PLUGIN_ROOT}/contexto/sistema-visual.md`, seção
**KV do brand book**, que é a autoridade visual deste deck.

## ENTRADAS

- O conteúdo: o que a apresentação precisa dizer, para quem e para decidir o quê.
- Fotos novas, se houver. As que já vêm com o plugin estão no catálogo abaixo.
- Fontes instaladas na máquina que gera **e** na que apresenta: **GC Quark** (licença
  comercial da Glyphonic, não versionada aqui: peça o arquivo ao time de marca),
  **Inter Tight** e **Playfair Display** (Google Fonts). Sem elas o PowerPoint troca
  por uma fonte de sistema e o KV some. Cheque com `ls ~/Library/Fonts | grep -iE
  "quark|intertight|playfair"` antes de gerar.

## SAÍDAS

- `.pptx` gerado por `scripts/gerar_deck.py` a partir de um envelope JSON. Formas
  nativas e editáveis: o mosaico (vetor do brand book), os cartões e os aparelhos são
  shapes, não imagens.
- Uma prévia renderizada, conferida slide a slide, antes de entregar (ver FLUXO).

## FLUXO

1. **Narrativa primeiro, layout depois.** Com o `rumbo-core` instalado, rode o fluxo
   de narrativa do `rumbo-deck` (arco, uma ideia por slide, título que afirma). Sem
   ele, escreva o arco você mesmo e diga isso ao usuário.
2. **Escolha um layout por slide** em `referencia/layouts.md`. O catálogo existe para
   que ninguém invente slide fora do KV. Se nenhum serve, diga qual falta, não improvise.
3. **Escreva o envelope** partindo de `scripts/exemplo-deck.json` (institucional) ou
   `scripts/exemplo-campanha.json` (variáveis das peças aprovadas). Caminho de foto e de
   print é relativo a `assets/` ou ao próprio envelope.
4. **Gere:**
   ```bash
   python3 -m venv /tmp/gdp-deck && /tmp/gdp-deck/bin/pip install -q -r "${CLAUDE_SKILL_DIR}/scripts/requirements.txt"
   /tmp/gdp-deck/bin/python "${CLAUDE_SKILL_DIR}/scripts/gerar_deck.py" envelope.json saida.pptx
   ```
5. **Confira a prévia.** No Mac com PowerPoint, exporte para PDF por AppleScript
   (`save active presentation ... as save as PDF`) e olhe as páginas; com LibreOffice,
   `soffice --headless --convert-to pdf`. Procure texto vazando de cartão, título em
   mais linhas que o espaço, e fonte substituída (liste as fontes do PDF: tem de
   aparecer `GCQuark`, `InterTight` e `PlayfairDisplay`).

## O KV, em regras que o gerador já aplica e que o envelope não pode furar

**Tipografia, na hierarquia do brand book:**

| Fonte | Papel | Onde entra |
|---|---|---|
| GC Quark | Display da marca, a voz mais forte | Título da capa, palavra vazada gigante de seção, "Obrigado.", números de destaque, numeração de página |
| Inter Tight | Texto e títulos de conteúdo, como no site | Títulos (Light/Medium com trecho em SemiBold), corpo, etiquetas em pílula |
| Playfair Display | Manchete editorial pontual | Só no layout `editorial`: frase de virada, manifesto, "Veja como funciona:" |

Playfair aparece no máximo em um ou dois slides por deck. Se aparecer em todo slide,
deixa de ser destaque. GC Quark nunca vai em parágrafo.

**Mosaicos: exatamente os do brand book, nunca redesenhados.** O gerador não cria
mosaico: ele desenha os caminhos vetoriais extraídos do PDF (`assets/mosaicos/`), com
forma, cor e empilhamento originais, e recorta com uma máscara da cor do fundo, como o
próprio brand book faz. São duas composições: **capa** (págs. 1 e 20, em `multicor` e
`navy`) e **cores** (págs. 8 a 14, em `verde`, `quente`, `azul` e `multicor`). O campo
`familia` escolhe a versão; `mosaico` escolhe a composição pelo nome. Não desenhe
mosaico à mão nem com outro script: se o brand book ganhar composição nova, rode
`scripts/extrair_mosaicos.py` sobre o PDF novo (precisa de `pymupdf`).

As peças aprovadas da campanha trouxeram mais duas, em roxo e laranja: **aprovado-canto**
(4 × 2, do post "Tem receita na mão") e **aprovado-faixa** (6 × 2, do rodapé dos
e-mails). Elas chegaram em bitmap, então foram reconstruídas célula a célula em
`scripts/mosaicos_aprovados.py`, com as mesmas primitivas das peças. Composição nova de
peça aprovada entra lá, descrita célula a célula, e nunca por sorteio.

**Cor.** Navy `#171B33` é a base escura de todas as famílias. Lima `#9FC418` destaca
trecho de título, sobre navy ou em corpo grande (32 pt ou mais) sobre branco, como no
site. Em texto pequeno sobre branco, lima não passa contraste: use navy em SemiBold.
Laranja é fundo de seção ou botão, nunca texto.

**Fotos: momento de uso, não sorriso de banco de imagem.** Toda foto mostra um dos
momentos em que o Guia entra: a consulta, a receita, o medicamento na mão, o cuidador
junto do paciente, o paciente consultando o Guia na tela. Foto de gente sorrindo para a
câmera sem nada desses momentos não entra. Se faltar foto do momento certo, use um
layout sem foto (`passos`, `numeros`, `editorial`, `produto`) em vez de forçar.

**Telas mostram o Guia.** Toda tela de celular ou computador que aparece, desenhada ou
fotografada, mostra o print do site em `assets/site/`. Aparelho desenhado: o layout
`produto` já faz. Aparelho em foto nova: rode `scripts/aplicar_tela.py` com os quatro
cantos da tela (ver o preset em `scripts/telas.json`) antes de usar a foto.

**Pegada tech.** Vem do produto, não de clichê: aparelhos com o site, a barra de busca
"Digite o nome do medicamento… / BUSCAR AGORA", a grade fina sobre navy e os pontos
lima. Nada de circuito, holograma ou código na tela.

## Variáveis das peças aprovadas (campanha out/2026)

Cinco peças aprovadas (três posts e dois e-mails) ampliam o que o brand book mostra. O
gerador as transforma em seis layouts: `chamada`, `moldura`, `hero`, `passos_lista`,
`beneficios` e `assinatura`. O que elas ensinam e vale para qualquer desdobramento:

| Variável | Como é nas peças | Onde o gerador aplica |
|---|---|---|
| Título com contraste de peso | Inter Tight Light com trechos em Bold de verdade, entrelinha justa: "**Tem receita na mão** / e não sabe por **onde** / **começar?**" | `**trecho**` em qualquer título de Inter Tight vira a face Bold |
| Verde-escuro no título | `#004B24` sobre branco, com apoio em lima | `chamada`, `beneficios`, `assinatura` |
| Moldura de cor | Painel lima `#9FC418`, laranja `#E55811` ou roxo `#5B296E` com a foto recortada dentro, título branco embaixo | `moldura` (`cor`), `hero` |
| Frase gigante minúscula | Chamada em caixa-alta leve ("COMO USAR O") e a frase em Inter Tight ExtraBold minúscula ("guia do paciente", "sem labirinto.") | `hero` |
| Passos com círculo vazado | Número em círculo de traço fino, título em Bold, texto cinza | `passos_lista` |
| Pílula de ação | Lima, texto branco, seta: "Faça sua busca agora →" | campo `cta` |
| Barras de benefício | Barra roxa com ícone em círculo branco de borda roxa | `beneficios` |
| Linhas de construção | Fios finos de círculo e reta na grade do mosaico, cinza no branco e brancos na foto, sempre atrás | `chamada` |
| Assinatura | Logo com ".com.br", cartão de QR com "Aponte a câmera do seu celular e faça sua pesquisa.", botão de vídeo | `logo_dominio`, campo `qr`, `assinatura` |

Regras que vêm junto:
- **Uma cor de moldura por slide**, e no máximo duas cores de moldura por deck.
- **Lima em texto sobre branco só como nas peças**: apoio de 18 pt ou mais logo abaixo
  de um título verde. Fora disso, a regra de contraste de cima vale.
- **O mosaico roxo+laranja não se mistura com as famílias do brand book** no mesmo slide.
- **QR só com destino real.** O campo `qr` recebe a URL; sem URL, o cartão não aparece.

## Deck comercial e tech (B2B)

**Claro primeiro.** A preferência do time é branco e laranja, com pouco fundo escuro:
os layouts tech saem em branco com grade cinza e acentos laranja, e os painéis de
destaque (`topicos`, `diferenciais`, `blocos`, `duas_colunas`) saem em laranja. Navy
fica para quando pedirem (`tom: "navy"`, `painel: "navy"`), e no máximo um ou dois
slides por deck. Fecho de deck comercial usa o mosaico colorido (`familia: "multicor"`).

**O labirinto é a imagem da dor.** A fundadora gosta da ideia do labirinto para falar
da jornada fragmentada. O layout `labirinto` a redesenha no KV: o paciente no centro,
as vias de acesso nos cantos, cada caminho tracejado terminando num beco (×), e as dores
listadas ao lado com marcadores de mosaico. Use-o no lugar do labirinto 3D antigo.

A mandala com o celular no centro (`ecossistema`, modo `conectado`) está aprovada como
slide de solução: não mude a composição.

Para a indústria, o médico ou investidor, o deck fala de produto, dados e operação, não
só de impacto em saúde. Os layouts `ecossistema`, `arquitetura`, `blocos`,
`duas_colunas`, `solucoes`, `telas` e `diferenciais` existem para isso: diagrama em vez
de ilustração, print real em aparelho desenhado, número com fonte, navy com grade fina.

- **Termos técnicos valem aqui** (PCDT, ANS, PBM, PSP): o leitor é do setor. O de-para
  do paciente continua valendo em qualquer citação do que o paciente lê.
- **Print real do produto** entra pelos campos `tela`, `telas` e `tela_desktop`, com
  caminho relativo ao envelope. Sem print, use o esquema desenhado de `solucoes`, que se
  apresenta como ilustração; nunca monte uma tela falsa com dados inventados.
- **Ilustração genérica** (clip-art, labirinto 3D, bonecos) sai e dá lugar a um layout
  de diagrama.
- **Afirmação sobre IA e infraestrutura** só com o que a empresa declara. Sem nome de
  modelo, fornecedor ou certificação que não esteja no material de origem.

## Catálogo de fotos (`assets/fotos/`)

| Arquivo | Momento | Bom para |
|---|---|---|
| `consultorio-medico-paciente.jpg` | Profissional de saúde anota na prancheta, paciente em primeiro plano | Diagnóstico, receita, relação médico-paciente |
| `medicamento-cartela.jpg` | Mãos segurando cartelas de comprimido | Medicamento, uso contínuo, custo do tratamento |
| `cuidador-paciente-celular.jpg` | Casal idoso, um cuida do outro, celular na mão | Cuidador, apoio, família |
| `paciente-consultando-guia.jpg` | Mão com celular na home do Guia, notebook com o site ao fundo | Produto, busca, tecnologia |
| `consulta-paciente-idosa.jpg` | Paciente idosa sorri para a médica, que preenche a ficha | Consulta, primeira receita. Da peça aprovada: resolução baixa, use em moldura até ~6 pol |
| `medica-atende-paciente.jpg` | Médica atende paciente de costas, estetoscópio, olhar no papel | Consulta, relação médico-paciente. Da peça aprovada: até ~5 pol |
| `parceria-reuniao.jpg` | Aperto de mão em reunião com equipe de saúde | **Só** parceria, indústria, B2B. Nunca para falar do paciente |

`_base/` guarda a foto original antes da troca de tela; não use direto no deck.

## Prints do site (`assets/site/`)

`home-desktop.jpg`, `home-mobile.png` (home inteira até "Como funciona"),
`como-funciona.jpg`, `para-quem-e.jpg`, `por-que-confiar.jpg`. Quando o site mudar,
troque os arquivos mantendo os nomes e rode `python aplicar_tela.py --preset
paciente-consultando-guia` para refazer a foto composta.

## Logo (`assets/logo/`)

Vetor extraído do próprio brand book: `logo-navy` (fundo claro), `logo-branco`,
`logo-lima-branco` (fundo escuro, como nos cartões de vidro), `logo-lima-navy` e o
símbolo isolado em três cores. Respiro mínimo de 24 px na proporção do brand book.

## DESVIOS

- **Vocabulário do paciente vale no slide.** Deck que sai para fora segue o de-para do
  `perfil.md` ("Gratuito pelo SUS", "Grátis na farmácia", "Pelo seu convênio").
  Deck interno de governança pode usar os nomes técnicos.
- **Número leva fonte.** O layout `numeros` tem campo `fonte` e ele é obrigatório:
  número de preço, cobertura ou disponibilidade sem origem não sai.
- **O template institucional de 18 páginas** (`Guia do Paciente PPT Presentation.pptx`)
  usa a paleta e a gramática anteriores ao brand book de abril/2026. Use só se pedirem
  explicitamente aquele arquivo; a gramática dele continua em `sistema-visual.md`.

## DELEGAÇÃO

Carregue a skill `rumbo-deck` para a narrativa e execute o fluxo dela com o binding
acima. A produção visual é sempre a deste arquivo. Onde o método conflitar com este
arquivo, **este arquivo vence**.
