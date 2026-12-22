# Catálogo de layouts · deck do Guia do Paciente

Um slide, um layout. Campos marcados com `*` são obrigatórios. Todo slide aceita
também `notas` (notas do apresentador) e `numerar: false`. **Comece pelos layouts das
apresentações finais**; os outros cobrem o que eles não cobrem.

Marcação de texto: `**forte**` e `==destaque==`, combináveis (`==**assim**==`).
`\n` quebra linha.

## Apresentações finais (nov/2026): o padrão

Fundo por `fundo`: `navy`, `laranja` ou `claro`. No envelope, `pe: {titulo, texto}` assina
o rodapé e `logo_cliente` põe a marca do evento no alto. `sobre` é a linha em caixa-alta
acima do título. `fonte` sai no rodapé e é obrigatória quando há número.

| Layout | Quando usar | Campos |
|---|---|---|
| `abertura` | Capa: foto + faixa de mosaico | `foto*`, `titulo*`, `sobre`, `apoio`, `data`, `mosaico` |
| `foto_frase` | Uma frase sobre momento real | `foto*`, `titulo*`, `apoio`, `lado`, `foco` |
| `numero_gigante` | Um número que para a sala | `valor*`, `unidade`, `texto*`, `foto`, `apoios` (até 2 `{valor, texto}`), `fonte*` |
| `numeros` | 2 a 4 números, com mapa do Brasil | `titulo*`, `numeros*` `{valor, unidade, rotulo}`, `mapa`, `fonte*` |
| `escada` | 3 ou 4 dores ou passos em degraus | `titulo*`, `itens*` `{titulo, texto}`, `janelas` (até 6 nomes de site) ou `foto` |
| `grade_icones` | 4 pontos com ícone | `titulo*`, `itens*` `{icone, titulo, texto}` |
| `etapas` | Processo de 3 a 5 etapas | `titulo*`, `apoio`, `etapas*` `{titulo, texto, selo, resultado}`, `destaque`, `barra` `{valor, rotulo, complemento}` |
| `caminhos` | As vias de acesso, com o celular | `titulo*`, `vias*` (até 6), `texto`, `destaque`, `tela_mobile` |
| `aparelho` | Print real na frente do mosaico | `titulo*` (curto), `texto`, `itens`, `tela`, `aparelho: "celulares"` + `telas`, `mosaico` |
| `depoimento` | Fala de médico ou paciente | `fala*`, `autor*`, `fonte`, `foto`, `playfair` |
| `perguntas` | Perguntas frequentes | `titulo*`, `itens*` `{icone, pergunta, resposta}` |
| `fotos_simbolo` | Fecho: fotos dentro do símbolo | `fotos*` (1 ou 3), `focos`, `titulo*`, `palavra`, `contato`, `qr` |
| `fecho_foto` | Fecho com foto e degradê | `foto*`, `texto*`, `titulo`, `cor` (`roxo`, `navy`, `laranja`), `qr` |

## Brand book, site, campanha e B2B

`mosaico` escolhe a composição pelo nome nos layouts que levam mosaico; `familia`
(`verde`, `quente`, `azul`, `multicor`, `navy`) escolhe a versão em `capa`, `secao` e `fecho`.

| Layout | Referência visual | Quando usar |
|---|---|---|
| `capa` | Capa do brand book | Abertura |
| `secao` | Páginas "cores" do brand book | Divisor de capítulo |
| `foto_texto` | Pág. 2 "valores" do brand book | Problema, contexto, uma ideia com foto de momento |
| `editorial` | Faixa "Veja como funciona:" do site | Frase de virada, manifesto. No máximo 2 por deck |
| `passos` | Seção "Como funciona" do site | Processo de 3 a 5 etapas |
| `cards` | Seção "Por que confiar" do site | 2 a 4 argumentos com foto |
| `perfis` | Seção "Para quem é" do site | Públicos, personas, segmentos |
| `produto` | Site em notebook e celular | Produto, demonstração, tecnologia |
| `vidro` | Cartões translúcidos das págs. 9 a 15 | Mensagem-síntese sobre foto inteira |
| `topicos` | Painel navy do template | 3 ou 4 tópicos numerados |
| `fecho` | Pág. 20 "Obrigado." | Encerramento e contato |
| `chamada` | Post aprovado "Tem receita na mão" | Abertura de campanha, pergunta do paciente |
| `moldura` | Posts aprovados com painel lima/laranja | Mensagem com foto de consulta |
| `hero` | Topo dos e-mails aprovados | Abertura forte, divisor com frase |
| `passos_lista` | Passos dos e-mails aprovados | Como usar, com o celular ao lado |
| `beneficios` | Barras roxas do e-mail "Sem labirinto" | Vias de acesso, benefícios |
| `assinatura` | Rodapé dos e-mails aprovados | Fecho de campanha, com QR |
| `labirinto` | Labirinto da jornada, redesenhado no KV | A dor: vias que não chegam ao paciente |
| `ecossistema` | Hub e vias de acesso | Dor (`fragmentado`, navy) e solução (`conectado`, celular no centro) |
| `arquitetura` | Diagrama de camadas | IA, dados, governança: fontes → núcleo → públicos |
| `blocos` | Cartões numerados | Problemas, pilares, premissas (2 a 4) |
| `duas_colunas` | Claro x navy com checks | Valor por público |
| `solucoes` | Colunas de cor por produto | Portfólio, modelo de negócio |
| `telas` | Celulares em escada | Fluxo de produto em telas reais |
| `diferenciais` | Texto + painel navy de números | Por que somos únicos, com fonte |

## capa
- `titulo*` em GC Quark, até duas linhas (use `\n`).
- `subtitulo`, `data`, `autor`, `familia` (`multicor` padrão ou `navy`: composição da capa; as outras: composição "cores"), `tam` (padrão 72).

## secao
- `titulo*` — linha em Inter Tight ao lado do número.
- `palavra` — palavra vazada gigante em GC Quark; padrão é o título. **Uma palavra**,
  curta, minúscula: "jornada", "acesso", "produto", "dados".
- `numero` ("01"), `familia` (`verde`, `quente`, `azul`, `multicor`, `navy`).

## foto_texto
- `foto*`, `titulo*`.
- `lado` (`esquerda` padrão ou `direita`), `foco` [x, y] de 0 a 1, `etiqueta`,
  `texto`, `itens` (até 3), `palavra` (vazada no topo, opcional), `tam` do título.

## editorial
- `frase*` em Playfair Display, até 3 linhas curtas.
- `apoio`, `mosaico` (padrão `faixa-multicor`), `seta` (padrão `true`), `tam` (padrão 40).

## passos
- `titulo*`, `passos*`: lista de `{titulo, texto}`, de 3 a 5.
- `etiqueta`, `destaque` (índice do cartão com borda lima; padrão o último).

## cards
- `titulo*`, `cards*`: lista de `{titulo, texto, foto, foco}`, de 2 a 4.
- `fundo` (padrão laranja `E45811`). O destaque do título sai em amarelo.

## perfis
- `titulo*`, `perfis*`: lista de `{foto, rotulo, texto, foco}`, 3 ou 4.
- `etiqueta`, `destaque` (índice do perfil aberto, com moldura lima e texto).

## produto
- `titulo*`.
- `etiqueta`, `texto`, `itens` (até 3), `dispositivos` (`ambos`, `notebook`,
  `celular`), `tela_desktop`, `tela_mobile` (padrão os prints da home),
  `busca` (barra de busca do site; padrão `true`), `nos` (pontos lima na grade).

## vidro
- `foto*`, `titulo*`.
- `texto`, `familia` (cores das camadas translúcidas), `foco`.

## topicos
- `titulo*`, `topicos*`: lista de `{titulo, texto}`, 3 ou 4.
- `etiqueta`, `foto` (com canto grande) ou `texto` no lugar dela.

## fecho
- `contato`: lista de linhas. `palavra` (padrão "Obrigado."), `dominio`,
  `familia` (padrão `navy`, como no brand book).

## chamada
- `foto*`, `titulo*` (Light com `**Bold**`, em verde `#004B24`).
- `texto` (apoio em lima, 18 pt), `fecho` (linha final em lima, use `**`), `qr` (URL),
  `foco`, `tam` (padrão 40), `mosaico` (padrão `aprovado-canto`). Sem número de página.

## moldura
- `foto*`, `titulo*` (branco; `**Bold**`).
- `cor` (`lima` padrão, `laranja`, `roxo`, `verde`, `navy`), `texto`, `foto_fundo`,
  `foco`, `foco_fundo`, `qr`, `tam` (padrão 30).

## hero
- `foto*`, `titulo*` — minúsculo, curto, até duas linhas: "guia do\npaciente".
- `chamada` (caixa-alta leve acima), `apoio`, `cor` (`laranja` padrão ou `lima`),
  `video` (`true` põe o botão de play sobre a foto), `tam` (padrão 88).

## passos_lista
- `titulo*` (`**Bold**` no começo), `passos*`: 3 ou 4 `{titulo, texto}`.
- `cta`, `tela_mobile`, `tela_mobile_2` (segundo celular).

## beneficios
- `titulo*` — a frase-assinatura, com `==**trecho**==` em lima.
- `beneficios*`: 2 a 4 `{texto, icone}`; `icone` é um caractere ("+", "♡", "%").
- `etiqueta`, `tam`.

## assinatura
- `titulo*` (`==**trecho**==` em lima).
- `video` (legenda do botão), `qr` (URL), `legal` (linha de direitos). Sem número.

## Envelope
- `rodape`: linha de confidencialidade em todo slide de conteúdo (book comercial).

## ecossistema
- `titulo*`, `nos*`: 4 a 6 `{titulo, texto}`.
- `modo` (`conectado` padrão ou `fragmentado`), `centro` (rótulo no modo fragmentado),
  `etiqueta`, `texto`, `tela_mobile`.

## arquitetura
- `titulo*`, `entradas*` (4 a 6 fontes), `camadas*` (3 ou 4 `{titulo, texto}`), `saidas*` (2 a 4).
- `etiqueta`, `texto`, `rotulo_entradas`, `rotulo_nucleo`, `rotulo_saidas`.
- Só afirme o que a empresa tem: nome de modelo, nuvem ou certificação não entram sem fonte.

## blocos
- `titulo*`, `blocos*`: 2 a 4 `{titulo, texto, tag, indice}`.
- `etiqueta`, `texto`, `destaque` (índice do bloco navy).

## duas_colunas
- `titulo*`, `colunas*`: 2 `{titulo, tag, itens}` (até 5 itens). A segunda sai em navy.

## solucoes
- `titulo*`, `solucoes*`: 2 a 4 `{publico, nome, itens, rodape}` e um visual: `tela`
  (print, num notebook), `mascote` (imagem num círculo) ou nenhum (esquema de interface
  desenhado, que é ilustração e não print). `cores` troca as cores das colunas.

## telas
- `titulo*`, `telas*`: 3 ou 4 `{tela, rotulo}` com prints reais do produto.
- `etiqueta`, `texto`, `itens`.

## diferenciais
- `titulo*`, `numeros*`: 3 ou 4 `{valor, rotulo}`, `fonte*`.
- `etiqueta`, `texto`, `citacao`, `tam_valor`.

## labirinto
- `titulo*`, `vias*`: 4 `{titulo, texto}`, nos cantos (sentido horário a partir do
  canto superior esquerdo).
- `dores`: até 4 `{titulo, texto}` numeradas; `gargalo`:
  `{fala, legenda}` (a fala do médico em Playfair); `etiqueta`, `texto`, `centro`.

## Tom dos layouts tech
- `produto` e `arquitetura` aceitam `tom` (`claro` padrão ou `navy`).
- `topicos` e `diferenciais` aceitam `painel` (`laranja` padrão, `navy`, `roxo`,
  `verde`, `lima`).

