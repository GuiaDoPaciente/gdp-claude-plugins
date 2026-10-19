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

> **Onde estão os arquivos.** `${CLAUDE_PLUGIN_ROOT}` é a raiz do plugin gdp-padroes:
> a pasta que contém `contexto/`, `temas/` e `skills/`, duas acima deste SKILL.md. O
> Claude Code a define. Em outro agente (o Codex, por exemplo), troque pela raiz real
> ao ler um caminho e ao rodar um comando, ou defina a variável no mesmo comando:
> `CLAUDE_PLUGIN_ROOT=<raiz> node ...`. `${CLAUDE_SKILL_DIR}` é a pasta deste SKILL.md.
> Os arquivos do método são do `rumbo-core`, e a skill dele os resolve pela raiz dele.

Binding. Método e condução no `rumbo-core`. Leia antes `${CLAUDE_PLUGIN_ROOT}/contexto/perfil.md`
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
- Uma prévia renderizada, conferida slide a slide, antes de entregar (etapas qa e slides).

## NAS ETAPAS DO MÉTODO

A conversa é a do `rumbo-deck`, pelo mapa de etapas dele (`estado.mjs --time
guiadopaciente`): pedido, storyline, lacunas, montar, qa, slides, checklist e entregar.
O Guia troca o motor e a conferência; a história, a ordem e as paradas são do método.
Sem o `rumbo-core`, escreva o arco você mesmo, siga a mesma ordem e diga isso ao usuário.

- **storyline:** os títulos de ação aprovados viram os slides do envelope, um por título.
- **montar:** escolha **um layout por slide** em `referencia/layouts.md`. O catálogo
  existe para que ninguém invente slide fora do KV; se nenhum serve, diga qual falta, não
  improvise. Escreva o envelope partindo de `scripts/exemplo-deck.json` (caminho de foto
  e de print é relativo a `assets/` ou ao próprio envelope) e gere:
  ```bash
  python3 -m venv /tmp/gdp-deck && /tmp/gdp-deck/bin/pip install -q -r "${CLAUDE_SKILL_DIR}/scripts/requirements.txt"
  /tmp/gdp-deck/bin/python "${CLAUDE_SKILL_DIR}/scripts/gerar_deck.py" envelope.json saida.pptx
  ```
- **qa e slides:** o `qa.sh` do método é para o motor dele, não para este. A conferência
  aqui é a prévia: no Mac com PowerPoint, exporte para PDF por AppleScript
  (`save active presentation ... as save as PDF`) e olhe as páginas; com LibreOffice,
  `soffice --headless --convert-to pdf`. Procure texto vazando de cartão, título em mais
  linhas que o espaço, e fonte substituída (liste as fontes do PDF: tem de aparecer
  `GCQuark`, `InterTight` e `PlayfairDisplay`). A régua de texto do método (travessão,
  vocabulário proibido) vale sobre o texto do envelope.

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

## Catálogo de fotos (`assets/fotos/`)

| Arquivo | Momento | Bom para |
|---|---|---|
| `consultorio-medico-paciente.jpg` | Profissional de saúde anota na prancheta, paciente em primeiro plano | Diagnóstico, receita, relação médico-paciente |
| `medicamento-cartela.jpg` | Mãos segurando cartelas de comprimido | Medicamento, uso contínuo, custo do tratamento |
| `cuidador-paciente-celular.jpg` | Casal idoso, um cuida do outro, celular na mão | Cuidador, apoio, família |
| `paciente-consultando-guia.jpg` | Mão com celular na home do Guia, notebook com o site ao fundo | Produto, busca, tecnologia |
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

Carregue a skill `rumbo-deck` e siga a condução dela, etapa por etapa, com o binding
acima. A produção visual é sempre a deste arquivo. Onde o método conflitar com este
arquivo, **este arquivo vence**. A condução e a régua são do método.
