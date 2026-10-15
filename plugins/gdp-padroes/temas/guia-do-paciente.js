/* Tema Guia do Paciente para o motor do rumbo-deck.

   ATENÇÃO: este tema serve para quadros e gráficos gerados em código que
   precisem sair na identidade do Guia do Paciente. Ele NÃO reproduz o
   template institucional de 18 páginas: aquele é preenchido, não gerado.
   Ver contexto/sistema-visual.md.

   Valores extraídos do arquivo "Guia do Paciente PPT Presentation.pptx"
   (18 slides, maio/2026), lendo o XML. */
module.exports = {
  autor: 'Guia do Paciente',

  // Paleta de produto. Deck de marca não usa este tema:
  // usa skills/deck-guia-do-paciente/scripts/gerar_deck.py, no KV do brand book.
  // Paleta vigente, do @theme do repositório (ADR 0035, identidade v6). O navy
  // 14152A do PPT institucional deixou de ser legado: agora é oficial, no papel
  // de superficie escura. O roxo 7030A0 segue fora da paleta.
  // Estes sao acentos EXPRESSIVOS: preenchimento de forma e fundo, nunca cor de
  // letra. Lima (1,86:1), laranja (2,83:1) e amarelo (1,67:1) reprovam AA como
  // texto em fundo claro; para texto use as variantes -ink em `neutros`.
  acentos: ['14152A', '2F62AC', 'F8B637', 'DB7C26', 'C33026', 'A1C518', '004B24'],

  fontes: { titulo: 'Inter Tight', corpo: 'Inter Tight' },

  neutros: {
    INK: '004B24',    // verde-escuro segue sendo a cor de autoridade
    TXT: '14152A',    // navy oficial como neutro de texto (16,73:1)
    MUT: '6B6B6B',    // piso de contraste, nunca 808080
    PAPER: 'FFFFFF',
    PAPER3: 'F7F7F5', // fundo de app
    // Variantes -ink: a cor da marca quando precisa virar letra em fundo claro.
    LIME_INK: '647A0F',
    AMBER_INK: '9A6705',
    ORANGE_INK: 'A95F1C'
  },

  // O símbolo em vetor está em assets/logo-simbolo.svg. O motor do deck aceita
  // PNG, então exporte a partir dele quando for usar logo no slide.
  logos: { emFundoClaro: null, emFundoEscuro: null },
  logoAspecto: 1.0    // o símbolo é quadrado (59,12 x 59,07)
};
