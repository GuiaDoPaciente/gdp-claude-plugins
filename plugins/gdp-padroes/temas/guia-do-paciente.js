/* Tema Guia do Paciente para o motor do rumbo-deck.

   ATENÇÃO: este tema serve para quadros e gráficos gerados em código que
   precisem sair na identidade do Guia do Paciente. Ele NÃO reproduz o
   template institucional de 18 páginas: aquele é preenchido, não gerado.
   Ver contexto/sistema-visual.md.

   Valores extraídos do arquivo "Guia do Paciente PPT Presentation.pptx"
   (18 slides, maio/2026), lendo o XML. */
module.exports = {
  autor: 'Guia do Paciente',

  // Paleta de produto, do @theme do repositório. Deck de marca não usa este tema:
  // usa skills/deck-guia-do-paciente/scripts/gerar_deck.py, no KV do brand book.
  // Lima e laranja NÃO servem como texto sobre fundo claro (2,02:1 e 3,14:1).
  // Aqui eles entram só como preenchimento de forma, nunca como cor de letra.
  acentos: ['004B24', '9FC418', 'C58700'],

  fontes: { titulo: 'Inter Tight', corpo: 'Inter Tight' },

  neutros: {
    INK: '004B24',    // verde-escuro é a cor de autoridade
    TXT: '202020',    // neutro de UI do produto
    MUT: '6B6B6B',    // piso de contraste, nunca 808080
    PAPER: 'FFFFFF',
    PAPER3: 'F7F7F5'  // fundo de app
  },

  // O símbolo em vetor está em assets/logo-simbolo.svg. O motor do deck aceita
  // PNG, então exporte a partir dele quando for usar logo no slide.
  logos: { emFundoClaro: null, emFundoEscuro: null },
  logoAspecto: 1.0    // o símbolo é quadrado (59,12 x 59,07)
};
