#!/usr/bin/env node
/**
 * Renderizador do artefato de produto do Guia do Paciente.
 *
 * Envelope entra, uma pagina de duas abas sai. Depois quem publica e a tool
 * Artifact do Claude, com a URL do artefato anterior, para manter o link.
 *
 * O que este script existe para impedir:
 *
 * 1. A GRADE REDIGITADA. O corte enxuto do one page e GERADO do envelope de
 *    roadmap, aqui. Roadmap mantido em dois lugares diverge em semanas, e a
 *    divergencia so aparece quando alguem decide com base no errado.
 * 2. O NUMERO DIGITADO. A tabela de indicadores e montada das leituras, e o
 *    marcador {{identificador}} no corpo e substituido aqui, pela leitura
 *    congelada na versao. O modelo explica numero; nao produz numero.
 * 3. A VERSAO ANTIGA QUE MUDA SOZINHA. Cada versao de one page guarda uma copia
 *    do roadmap que projetou. Publicar um roadmap novo nao pode alterar o que uma
 *    versao ja publicada mostra.
 *
 * Uso:
 *   node render.mjs --one-page envelope.json [--roadmap envelope-roadmap.json]
 *                   [--anterior .gdp-one-page/anterior.json]
 *                   [--saida .gdp-one-page/guia-do-paciente.html]
 *
 * Omitir --roadmap significa "o roadmap nao mudou nesta semana": o one page
 * aponta a mesma versao de novo, e o contador dele nao anda.
 */

import { readFileSync, writeFileSync, mkdirSync, existsSync } from "node:fs";
import { dirname } from "node:path";

// ---------------------------------------------------------------------------
// argumentos e arquivos do plugin
// ---------------------------------------------------------------------------

function args(argv) {
  const out = {};
  for (let i = 2; i < argv.length; i++) {
    if (!argv[i].startsWith("--")) continue;
    const chave = argv[i].slice(2);
    const proximo = argv[i + 1];
    if (proximo && !proximo.startsWith("--")) { out[chave] = proximo; i++; }
    else out[chave] = true;
  }
  return out;
}

const opts = args(process.argv);
const saida = opts.saida || ".gdp-one-page/guia-do-paciente.html";

function ler(caminho, obrigatorio = false) {
  if (!caminho || caminho === true || !existsSync(caminho)) {
    if (obrigatorio) {
      console.error(`[render] falta ${caminho || "o arquivo"}.`);
      process.exit(1);
    }
    return null;
  }
  try { return JSON.parse(readFileSync(caminho, "utf8")); }
  catch (e) { console.error(`[render] ${caminho} nao e JSON valido: ${e.message}`); process.exit(1); }
}

/** Arquivos do proprio plugin, resolvidos a partir deste script: assim o
 *  renderizador funciona tanto instalado quanto rodado do repositorio. */
const daqui = (rel) => readFileSync(new URL(rel, import.meta.url), "utf8");

const modelo = daqui("./modelo.html");
const motor = daqui("./base.css");
const tema = daqui("../../../temas/artefato.css");
const simbolo = daqui("../../../assets/logo-simbolo.svg")
  .replace(/<!--[\s\S]*?-->/g, "")
  .trim();

const novoOnePage = ler(opts["one-page"], true);
const novoRoadmap = ler(opts.roadmap);
/* O roadmap do Conselho e trilha propria, com contador proprio: ele anda por mes,
   para fora, e o roadmap quinzenal anda por semana, para dentro. Amarrar os dois
   contadores obrigaria a publicar um para mexer no outro. */
const novoConselho = ler(opts.conselho);
const anterior = ler(opts.anterior) ?? {};

/* Terceiro estado, entre "nao subiu" e "e versao": o RASCUNHO.
   Ele sobe na URL de sempre e aparece no seletor, mas nao consome numero de
   versao e nao entra na cadeia gravada. Existe porque os dois estados antigos
   nao davam conta do unico fluxo que a semana pede: mostrar o texto da semana
   para quem vai revisar, sem congelar nada, e sem tocar no que ja foi publicado.

   A regra que ele nao pode quebrar: a versao publicada continua intacta e
   selecionavel. Rascunho que apaga versao publicada foi o incidente de 11/09. */
const rascunho = opts.rascunho === true || opts.rascunho === "true";

// ---------------------------------------------------------------------------
// texto
// ---------------------------------------------------------------------------

const esc = (s) =>
  String(s ?? "")
    .replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;");

const nada = "não informado";

function num(v, casas = 1) {
  if (v == null || v === "" || Number.isNaN(Number(v))) return nada;
  return Number(v).toLocaleString("pt-BR", { minimumFractionDigits: 0, maximumFractionDigits: casas });
}
const sinal = (v, casas = 1) =>
  v == null || Number.isNaN(v) ? nada : `${v > 0 ? "+" : v < 0 ? "-" : ""}${num(Math.abs(v), casas)}`;

function data(d) {
  if (!d) return nada;
  const x = new Date(d);
  return Number.isNaN(x.getTime()) ? String(d) : x.toLocaleDateString("pt-BR");
}

/** Markdown minimo: titulo, paragrafo, lista, negrito, codigo. Nada de tabela,
 *  de proposito: tabela no corpo e o erro que a regua reprova antes de chegar aqui. */
function md(texto) {
  const linhas = String(texto ?? "").split("\n");
  const fora = [];
  let paragrafo = [];
  let lista = [];

  const inline = (s) =>
    esc(s)
      .replace(/`([^`]+)`/g, "<code>$1</code>")
      .replace(/\*\*([^*]+)\*\*/g, "<strong>$1</strong>");

  const fechaParagrafo = () => {
    if (paragrafo.length) { fora.push(`<p>${inline(paragrafo.join(" "))}</p>`); paragrafo = []; }
  };
  const fechaLista = () => {
    if (lista.length) { fora.push(`<ul>${lista.map((i) => `<li>${inline(i)}</li>`).join("")}</ul>`); lista = []; }
  };

  for (const l of linhas) {
    const t = l.trim();
    if (!t) { fechaParagrafo(); fechaLista(); continue; }
    const h = t.match(/^(#{2,4})\s+(.*)$/);
    if (h) { fechaParagrafo(); fechaLista(); fora.push(`<h3>${inline(h[2])}</h3>`); continue; }
    const li = t.match(/^[-*]\s+(.*)$/);
    if (li) { fechaParagrafo(); lista.push(li[1]); continue; }
    fechaLista();
    paragrafo.push(t);
  }
  fechaParagrafo(); fechaLista();
  return fora.join("\n");
}

// ---------------------------------------------------------------------------
// leituras: a serie de cada indicador, com a variacao apurada
// ---------------------------------------------------------------------------

/**
 * Junta as leituras desta versao com as ja congeladas nas anteriores. O marcador
 * precisa resolver mesmo quando a leitura veio numa versao passada, senao a
 * pagina publica um buraco no lugar do numero.
 */
function serieDeLeituras(envelope, historicoOnePage) {
  const todas = [];
  for (const v of historicoOnePage) todas.push(...((v.envelope ?? v).leituras ?? []));
  todas.push(...(envelope.leituras ?? []));

  const porSlug = new Map();
  for (const l of todas) {
    if (!l?.slug) continue;
    const lista = porSlug.get(l.slug) ?? [];
    // Mesma leitura reenviada numa versao nova sobrescreve a antiga.
    const i = lista.findIndex((x) => x.periodo === l.periodo);
    if (i >= 0) lista[i] = l; else lista.push(l);
    porSlug.set(l.slug, lista);
  }
  for (const [, lista] of porSlug)
    lista.sort((a, b) => String(b.periodo).localeCompare(String(a.periodo)));

  /* A serie herda das versoes anteriores, e por isso um indicador nunca saia da
     tabela: na virada de trimestre, os do objetivo encerrado seguiam aparecendo
     parados. `meta.indicadores` declara quais continuam nesta versao. Ausente,
     tudo continua, que e o comportamento das versoes ja publicadas. */
  /* `meta.leituras_ignoradas` tira da serie desta versao uma leitura congelada
     numa versao anterior, por slug e periodo, sem alterar a versao que a gravou.
     Serve para quando a comparacao certa e com outra leitura da serie. */
  for (const { slug, periodo } of envelope.meta?.leituras_ignoradas ?? []) {
    const lista = porSlug.get(slug);
    if (lista) porSlug.set(slug, lista.filter((l) => l.periodo !== periodo));
  }

  const ativos = envelope.meta?.indicadores;
  if (Array.isArray(ativos))
    for (const slug of [...porSlug.keys()]) if (!ativos.includes(slug)) porSlug.delete(slug);

  /* `meta.ordem_indicadores` fixa a ordem das linhas, por exemplo a do funil.
     Chave propria, e nao `meta.indicadores`, para que as versoes ja publicadas,
     que declaram esta lista sem pensar em ordem, continuem como estao. */
  const ordem = envelope.meta?.ordem_indicadores;
  if (Array.isArray(ordem)) {
    const pos = (s) => (ordem.includes(s) ? ordem.indexOf(s) : ordem.length);
    return new Map([...porSlug].sort(([a], [b]) => pos(a) - pos(b)));
  }
  return porSlug;
}

/** A direcao e semantica, e sai do cruzamento com sobe_e_bom. Nunca do sinal cru. */
function variacao(serie) {
  const [a, b] = serie;
  if (!a || !b || a.valor_num == null || b.valor_num == null) return null;
  const d = a.valor_num - b.valor_num;
  const pct = b.valor_num !== 0 ? (d / Math.abs(b.valor_num)) * 100 : null;
  const melhor = a.sobe_e_bom ?? b.sobe_e_bom ?? true;
  return {
    delta: d,
    pct,
    direcao: d === 0 ? "estavel" : d > 0 === !!melhor ? "melhorou" : "piorou",
    dias: Math.round((new Date(a.periodo) - new Date(b.periodo)) / 86400000) || null,
  };
}

/* Duas casas no valor exibido. Com uma so, uma leitura de 78,95% saia como 79%
   na tabela, e o documento passava a mostrar um numero que ninguem informou. */
const valorDe = (l) => (l?.texto ? esc(l.texto) : `${num(l?.valor_num, 2)}${esc(l?.unidade ?? "")}`);

/**
 * Substitui {{identificador}} e {{identificador.delta_pct}} pela leitura congelada.
 * Roda DEPOIS do markdown, sobre HTML ja escapado, e por isso injeta marcacao.
 */
function marcadores(html, porSlug) {
  return html.replace(/\{\{\s*([a-z0-9][a-z0-9-]*)(?:\.([a-z_]+))?\s*\}\}/gi, (todo, slug, campo) => {
    const serie = porSlug.get(slug);
    if (!serie?.length) return `<span class="marcador" title="leitura ausente">${esc(todo)}</span>`;
    const v = variacao(serie);
    let saida;
    if (!campo) saida = valorDe(serie[0]);
    else if (campo === "delta_pct") saida = v?.pct != null ? `${sinal(v.pct)}%` : nada;
    else if (campo === "delta") saida = v ? `${sinal(v.delta)}${esc(serie[0].unidade ?? "")}` : nada;
    else if (campo === "periodo") saida = esc(serie[0].periodo ?? nada);
    else saida = valorDe(serie[0]);
    return `<span class="marcador">${saida}</span>`;
  });
}

function tabelaIndicadores(porSlug) {
  if (!porSlug.size) return `<p class="vazio">Nenhum indicador registrado nesta versão.</p>`;

  /** Data curta sob o valor: a coluna de leitura saiu, e a data mora na celula
   *  a que ela pertence. Assim cada linha diz quando foi medida, mesmo quando
   *  uma metrica fecha no mes e a vizinha fecha na semana. */
  const dia = (p) => {
    if (!p) return "";
    const d = new Date(p);
    if (Number.isNaN(d.getTime())) return `<span class="quando">(${esc(p)})</span>`;
    return `<span class="quando">(${String(d.getUTCDate()).padStart(2, "0")}/${String(d.getUTCMonth() + 1).padStart(2, "0")})</span>`;
  };

  /* A meta ao lado do valor e o que faz a leitura dizer se esta bem ou mal sem
     ninguem precisar lembrar o plano de cabeca. Aceita rotulo proprio: numa curva
     de plano, "esperado" diz mais que "meta". */
  const meta = (l) => {
    const m = l?.meta;
    if (!m || m.valor == null) return "";
    const sinal = m.regra === "acima_de" ? "≥ " : m.regra === "abaixo_de" ? "≤ " : "";
    return `<br><span class="meta-leitura">${esc(m.rotulo ?? "meta")} ${sinal}${num(m.valor, 2)}${esc(l.unidade ?? "")}</span>`;
  };

  const linhas = [];
  for (const [slug, serie] of porSlug) {
    const a = serie[0];
    const v = variacao(serie);
    /* A variacao virou parenteses dentro do atual. O sinal de mais ou de menos
       carrega a direcao sozinho, e por isso a palavra saiu: a regra da casa
       proibe estado que dependa SO de cor, e o sinal e forma, nao tinta. */
    const var_ = v
      ? ` <span class="delta dir ${v.direcao}">(${sinal(v.delta)}${esc(a.unidade ?? "")})</span>`
      /* Sem base de comparacao nao se escreve nada aqui: a coluna Anterior ja
         diz que nao ha leitura anterior, e repetir a ausencia gastava uma linha
         e abria um buraco entre o valor e a data. */
      : "";

    linhas.push(`<tr>
      <td><span class="nome">${esc(a.nome || slug)}</span>${a.definicao ? `<span class="def">${esc(a.definicao)}</span>` : ""}</td>
      <td class="n">${serie[1] ? `${valorDe(serie[1])}<br>${dia(serie[1].periodo)}` : `<span class="def">${nada}</span>`}</td>
      <td class="n"><span class="atual">${valorDe(a)}</span>${var_}<br>${dia(a.periodo)}${meta(a)}</td>
      <td class="obs">${esc(a.observacao ?? "")}${a.fonte ? `<span class="def">origem: ${esc(a.fonte)}</span>` : ""}</td>
    </tr>`);
  }

  return `<div class="rolagem"><table class="indicadores">
    <thead><tr><th>Indicador</th><th>Anterior</th><th>Atual</th><th>O que ela diz</th></tr></thead>
    <tbody>${linhas.join("")}</tbody>
  </table></div>`;
}

// ---------------------------------------------------------------------------
// roadmap
// ---------------------------------------------------------------------------

const alca = (i) => i.payload ?? i;

function chips(item) {
  const issues = alca(item).issues ?? [];
  if (!issues.length) return "";
  return `<span class="chips">${issues
    .map((q) => {
      const critica = /urgent|high|p0|p1/i.test(q.prioridade ?? "");
      const fechada = !!q.concluida_em || /done|closed|completed/i.test(q.estado ?? "");
      const classes = ["chip", critica ? "critica" : "", fechada ? "fechada" : ""].filter(Boolean).join(" ");
      const titulo = esc(`${q.titulo ?? ""}${q.prioridade ? ` (${q.prioridade})` : ""}${q.estado ? `, ${q.estado}` : ""}`);
      return q.url
        ? `<a class="${classes}" href="${esc(q.url)}" target="_blank" rel="noopener" title="${titulo}">${esc(q.id ?? "")}</a>`
        : `<span class="${classes}" title="${titulo}">${esc(q.id ?? "")}</span>`;
    })
    .join("")}</span>`;
}

/**
 * Tres tons, e nenhum deles e decoracao:
 *   risco    o que a conversa da semana discute, com barra de atencao
 *   previsto planejado e ainda nao comecado, em italico apagado
 *   cortado  o que saiu do escopo, riscado e apagado
 *
 * "cortado" nao apaga o item da grade de proposito. A decisao de largar e
 * informacao, e costuma ser a mais valiosa do trimestre: some com a linha e
 * some com o registro de que alguem decidiu.
 */
const TONS = { risco: "risco", previsto: "previsto", cortado: "cortado" };

function celula(item, comChips) {
  const a = alca(item);
  const tom = TONS[a.destaque] ?? TONS[a.tom] ?? "";
  /* O alvo da celula e o que transforma a barra de risco em afirmacao verificavel:
     sem ele, "risco" e opiniao; com ele, e o acumulado ficando abaixo do numero. */
  /* A barra de risco e forma, e precisa de palavra junto: quem nao separa a cor
     da barra do resto da celula le "risco" pelo rotulo, nao pela tinta. */
  const rotulo = [tom === "risco" ? "em risco" : "", a.alvo ?? ""].filter(Boolean).join(" · ");
  const alvo = rotulo ? `<span class="alvo">${esc(rotulo)}</span>` : "";
  return `<div class="celula${tom ? " " + tom : ""}">${esc(item.texto)}${alvo}${comChips ? chips(item) : ""}</div>`;
}

function estacionamento(itens, subtitulo) {
  /* `estacionamento.priorizar` sobe o item para o topo, com etiqueta, na ordem em
     que foi declarado. O resto mantem a ordem do envelope. */
  const todos = itens.filter((i) => alca(i).estadoNnl === "parking");
  const priorizado = (i) => !!alca(i).estacionamento?.priorizar;
  const parados = [...todos.filter(priorizado), ...todos.filter((i) => !priorizado(i))];
  if (!parados.length) return "";
  return `<div class="bloco">
    <h2>Estacionamento</h2>
    <p class="subtitulo">${esc(subtitulo ?? "Não priorizado neste trimestre, e ainda assim vivo o bastante para voltar à conversa.")}</p>
    <ul class="estacionamento">${parados
      .map((i, n) => {
        const p = alca(i);
        const e = p.estacionamento ?? {};
        /* A regua sutil marca onde termina o priorizado: no primeiro item sem
           etiqueta, e so quando houve algum priorizado antes dele. */
        const divisa = n > 0 && !e.priorizar && priorizado(parados[n - 1]);
        return `<li${divisa ? ` class="divisa"` : ""}>
          <span class="etiquetas">
            <span class="tipo">${esc(e.tipo ?? "sem tipo")}</span>
            ${e.priorizar ? `<span class="tipo priorizar">priorizar</span>` : ""}
          </span>
          <span class="parado-corpo">
            <b>${esc(i.texto)}</b>
            ${p.descricao ? `<span class="parado-desc">${esc(p.descricao)}</span>` : ""}
            ${e.motivo ? `<span class="criterio">${esc(e.motivo)}</span>` : ""}
          </span>
        </li>`;
      })
      .join("")}</ul>
  </div>`;
}

/**
 * A grade. `comChips` e a unica diferenca entre o corte detalhado (aba Roadmap) e
 * o enxuto (dentro do one page). O enxuto e gerado do mesmo dado, nunca redigitado:
 * e por isso que os dois nao podem divergir.
 */
function grade(env, comChips) {
  if (!env) return `<p class="vazio">Nenhum roadmap publicado ainda. A grade aparece quando houver um.</p>`;
  const meta = env.meta ?? {};

  /* VISIBILIDADE POR CELULA. `payload.cortes` declara em que cortes a celula
     aparece: ["detalhado"] a esconde do enxuto, ["enxuto"] a esconde do
     detalhado, e ausente significa os dois, que e o padrao e o caso comum.

     Existe para resolver o conflito real entre os dois leitores. O detalhado
     governa por dentro e quer a ocorrencia urgente da semana; o enxuto e a
     leitura de quem entra uma vez e precisa que ela continue enxuta. Antes
     disso, a unica forma de tirar algo do one page era tirar do roadmap, e
     entao o trabalho desaparecia das duas leituras.

     O que ela NAO e: um segundo roadmap. A celula continua uma, com um slug e
     uma coluna. O que se declara e onde ela e lida, e isso fica escrito no
     envelope em vez de virar duas grades para manter em dia. */
  const corte = comChips ? "detalhado" : "enxuto";
  const noCorte = (i) => {
    const c = alca(i).cortes;
    return !Array.isArray(c) || c.length === 0 || c.includes(corte);
  };

  const itens = (env.itens ?? []).filter((i) => alca(i).estadoNnl !== "parking").filter(noCorte);

  if (meta.modo === "now_next_later") {
    const grupos = { now: [], next: [], later: [] };
    for (const i of itens) (grupos[alca(i).estadoNnl] ?? grupos.later).push(i);
    const bloco = (titulo, lista) => `<div class="coluna-nnl">
      <h3>${titulo}</h3>
      ${lista.length
        ? `<ul>${lista.map((i) => `<li>${esc(i.texto)}${alca(i).criterio ? `<span class="criterio">Conclui quando: ${esc(alca(i).criterio)}</span>` : ""}${comChips ? chips(i) : ""}</li>`).join("")}</ul>`
        : `<p class="vazio">Vazio.</p>`}
    </div>`;
    return `<div class="nnl">${bloco("Agora", grupos.now)}${bloco("Proximo", grupos.next)}${bloco("Depois", grupos.later)}</div>`;
  }

  const faixas = meta.faixas ?? [];
  const semanas = meta.colunas ?? [];
  if (!faixas.length || !semanas.length)
    return `<p class="vazio">Roadmap em linha do tempo sem faixas ou colunas declaradas.</p>`;

  /* O corte enxuto NAO e um segundo roadmap: ele e o detalhado agrupado. Cada
     coluna declara em que grupo cai, e o enxuto renderiza os grupos. E isso que
     permite a semana no detalhado e a quinzena no one page sem manter duas
     grades, que divergiriam em semanas.

     Sem grupos declarados, os dois cortes usam as mesmas colunas, que e o
     comportamento de antes. */
  const grupos = meta.grupos ?? [];
  const agrupar = !comChips && grupos.length > 0;
  const colunas = agrupar ? grupos : semanas;
  const grupoDe = new Map(semanas.map((c) => [c.slug, c.grupo]));
  const naColuna = (i, c) =>
    agrupar ? grupoDe.get(alca(i).coluna) === c.slug : alca(i).coluna === c.slug;

  const cabecalho = colunas
    .map((c) => `<th scope="col" class="${c.atual ? "agora" : ""}">${esc(c.rotulo)}</th>`)
    .join("");

  const corpo = faixas
    .map((f) => {
      const celulas = colunas
        .map((c) => {
          let achados = itens.filter((i) => alca(i).faixa === f.slug && naColuna(i, c));
          /* Agrupar semanas junta o esforco que atravessa a quinzena, e o mesmo
             texto aparecia duas vezes na celula. No enxuto isso e ruido: quem le
             a quinzena quer saber que a frente esta em curso, nao quantas semanas
             ela ocupa. O detalhado continua mostrando semana a semana. */
          if (agrupar) {
            const vistos = new Set();
            achados = achados.filter((i) => !vistos.has(i.texto) && vistos.add(i.texto));
          }
          return `<td class="${c.atual ? "agora" : ""}">${achados.map((i) => celula(i, comChips)).join("")}</td>`;
        })
        .join("");
      const outros = f.tipo === "outros" ? " outros" : "";
      return `<tr><th scope="row" class="faixa${outros}">${esc(f.titulo)}${
        f.aposta ? `<span class="aposta">${esc(f.aposta)}</span>` : ""
      }</th>${celulas}</tr>`;
    })
    .join("");

  /* A largura minima acompanha o numero de colunas: com quinzena eram quatro e
     cabiam na folha; com semana sao nove e a grade rola dentro do container. Fixar
     um valor unico espremia as nove ou desperdicava espaco nas quatro. */
  /* Colunas de tempo de largura igual, cheias ou vazias. Com a largura automatica
     a coluna cheia empurrava as vazias, e o trimestre parecia acabar onde o texto
     acabava: o espaco em branco do futuro tambem e informacao. */
  const colgroup = `<colgroup><col class="col-faixa">${colunas.map(() => "<col>").join("")}</colgroup>`;
  return `<div class="rolagem"><table class="grade grade-fixa" style="min-width: calc(12rem + ${colunas.length} * 10.5rem)">
    ${colgroup}
    <thead><tr><th scope="col">Objetivo</th>${cabecalho}</tr></thead>
    <tbody>${corpo}</tbody>
  </table></div>`;
}

// ---------------------------------------------------------------------------
// one page
// ---------------------------------------------------------------------------

function objetivos(itens) {
  const okrs = itens.filter((i) => i.kind === "okr");
  if (!okrs.length) return "";
  return `<div class="bloco">
    <h2>Objetivos em destaque</h2>
    <ul class="objetivos" data-n="${okrs.length}">${okrs
      .map((o) => {
        const p = o.payload ?? {};
        const abandonado = p.estado === "abandonado";
        return `<li class="objetivo${abandonado ? " abandonado" : ""}">
          <span class="valor">${esc(p.destaque ?? nada)}</span>
          <span class="enunciado">${esc(o.texto)}</span>
          ${p.situacao ? `<span class="situacao">${esc(p.situacao)}</span>` : ""}
          ${abandonado ? `<span class="nota">Abandonado no trimestre</span>` : ""}
        </li>`;
      })
      .join("")}</ul>
  </div>`;
}

const GENEROS = {
  decisao_roadmap: "Decisão que move o roadmap",
  risco: "Risco",
  pergunta: "Pergunta aberta",
  nota_metodo: "Nota de método",
  dependencia: "Dependência externa",
  proximo_passo: "Próximo passo",
};

/** Devolve so o miolo: quem embrulha e o chamador, porque este bloco divide a
 *  linha com a tabela de indicadores e nao pode trazer bloco proprio. */
function decisoes(itens) {
  const lista = itens.filter((i) => i.kind === "decisao");
  if (!lista.length)
    return `<p class="vazio">Nenhuma decisão nesta versão, e isso está declarado.</p>`;

  // Ordem do metodo: o que exige resposta de alguem vem primeiro.
  const ordem = ["pergunta", "decisao_roadmap", "risco", "dependencia", "nota_metodo", "proximo_passo"];
  lista.sort((a, b) => ordem.indexOf(a.genero) - ordem.indexOf(b.genero));

  return `<ul class="decisoes">${lista
      .map((d) => {
        const p = d.payload ?? {};
        const exige = [];
        if (d.afeta_roadmap_slug) exige.push(`<span><b>Move</b> ${esc(d.afeta_roadmap_slug)}</span>`);
        if (p.impacto) exige.push(`<span><b>Impacto</b> ${esc(p.impacto)}</span>`);
        if (p.quem_resolve) exige.push(`<span><b>Resolve</b> ${esc(p.quem_resolve)}</span>`);
        if (p.afeta_indicador) exige.push(`<span><b>Afeta</b> ${esc(p.afeta_indicador)}</span>`);
        if (p.prazo) exige.push(`<span><b>Prazo</b> ${data(p.prazo)}</span>`);
        if (p.quem) exige.push(`<span><b>Com</b> ${esc(p.quem)}</span>`);
        if ((d.escala_para ?? []).length)
          exige.push(`<span class="para">Para ${esc(d.escala_para.join(", "))}</span>`);
        return `<li class="decisao ${esc(d.genero ?? "")}">
          <span class="genero">${esc(GENEROS[d.genero] ?? d.genero ?? "Item")}</span>
          <p>${esc(d.texto)}</p>
          ${exige.length ? `<span class="exige">${exige.join("")}</span>` : ""}
        </li>`;
      })
      .join("")}</ul>`;
}

/**
 * A tabela entra DENTRO da secao de indicadores da prosa, logo apos os paragrafos
 * dela. Renderizar as duas como blocos irmaos punha "Indicadores" na tela duas
 * vezes seguidas, e separava a tabela do texto que existe para explica-la.
 *
 * O titulo procurado e o mesmo que a regua do metodo usa para achar digito solto:
 * se o corpo nao tiver secao de indicador, a tabela cai no fim, rotulada.
 */
/**
 * Bloco de prosa, com a decisao de coluna unica ou duas colunas tomada AQUI e nao
 * no CSS. Duas colunas preenchem a folha e preservam a medida de leitura, mas um
 * bloco de um paragrafo virava duas colunas de duas linhas, que le pior que o
 * paragrafo inteiro. CSS nao conta paragrafo; o renderizador conta.
 */
function blocoProsa(html) {
  if (!html.trim()) return "";
  // Lista ocupa a folha inteira em coluna unica: bullet e curto, entao a medida
  // longa nao atrapalha, e partir uma lista em duas colunas quebra a sequencia
  // que o leitor esta seguindo.
  if (/<ul>|<ol>/.test(html)) return `<div class="bloco prosa prosa-larga">${html}</div>`;

  // Dois paragrafos ja se distribuem bem, um em cada coluna. O caso ruim e o de
  // um so, que a coluna parte no meio da frase.
  const paragrafos = (html.match(/<p>/g) ?? []).length;
  return `<div class="bloco prosa${paragrafos >= 2 ? " prosa-duas" : ""}">${html}</div>`;
}

/**
 * Indicadores e acao e decisao voltaram a ocupar a linha inteira, uma sob a
 * outra. A tabela cabe sem espremer a observacao, e os cartoes de decisao usam
 * a largura para caber tres por linha, que e onde eles param de ser uma pilha.
 *
 * O titulo da secao pertence a este bloco. Se o corpo trouxer uma secao chamada
 * "Indicadores", o titulo dela sai, senao a tela mostra o mesmo titulo duas vezes.
 */
/* O subtitulo sai das leituras. Escrito a mao, ele dizia "quatro, todas
   apuradas a mao" numa versao com duas leituras vindas do Amplitude. */
const POR_EXTENSO = ["Nenhuma", "Uma", "Duas", "Três", "Quatro", "Cinco", "Seis", "Sete", "Oito", "Nove", "Dez"];
function subtituloIndicadores(porSlug) {
  const atuais = [...porSlug.values()].map((serie) => serie[0]);
  const n = atuais.length;
  const qtd = `${POR_EXTENSO[n] ?? n} ${n === 1 ? "leitura" : "leituras"}`;
  const manuais = atuais.every((l) => /^manual/i.test(l?.fonte ?? ""));
  if (manuais) return `${qtd}, ${n === 1 ? "apurada" : "todas apuradas"} à mão.`;
  return `${qtd}, com a origem de cada uma na última coluna.`;
}

function secoesFinais(prosa, tabela, itensDecisao, semIndicador, subtitulo) {
  const limpa = prosa.replace(/<h3>[^<]*[Ii]ndicador[^<]*<\/h3>/g, "");
  /* Sem indicador ativo, a secao continua na pagina e diz por que esta vazia:
     sumir com ela esconderia que a versao nao mediu nada. */
  const indicadores = semIndicador
    ? `<p class="vazio">${esc(semIndicador)}</p>`
    : `<p class="subtitulo">${esc(subtitulo)}</p>
      ${tabela}
      <p class="legenda">Valores congelados nesta versão. Não mudam quando a leitura mudar depois.</p>`;
  return `${blocoProsa(limpa)}
    <div class="bloco">
      <h2>Indicadores que importam</h2>
      ${indicadores}
    </div>
    <div class="bloco">
      <h2>Ação e decisão</h2>
      <p class="subtitulo">O que se decidiu, o que trava, e o que precisa de resposta.</p>
      ${decisoes(itensDecisao)}
    </div>`;
}

function painelOnePage(env, roadmapProjetado, porSlug) {
  const corpo = marcadores(md(env.body_md ?? ""), porSlug);
  return `<section class="painel" role="tabpanel" data-alvo="one-page" aria-labelledby="aba-one-page">
    ${env.insight ? `<div class="bloco insight-cerca"><p class="insight">${esc(env.insight)}</p></div>` : ""}
    ${objetivos(env.itens ?? [])}
    <div class="bloco">
      <h2>Roadmap, corte enxuto${roadmapProjetado ? ` (v${roadmapProjetado.__versao ?? env.meta?.roadmapVersao ?? "?"})` : ""}</h2>
      ${grade(roadmapProjetado, false)}
    </div>
    ${secoesFinais(
      corpo,
      tabelaIndicadores(porSlug),
      env.itens ?? [],
      porSlug.size ? null : env.meta?.indicadores_nota ?? null,
      subtituloIndicadores(porSlug),
    )}
  </section>`;
}

/**
 * Roadmap do Conselho: dois slides inteiros, um sob o outro, no formato do deck.
 * Nao e o corte enxuto nem o detalhado. E a leitura de fora: o que ja esta de pe
 * e o que sai no lancamento, sem quinzena e sem ocorrencia.
 *
 * O estado nao depende de cor: o slide entregue vem preenchido e com selo escrito,
 * o slide a caminho vem em superficie clara com borda. Preenchimento e forma.
 */
/* Na linha o farol e so a bola. O rotulo ao lado dela roubava a leitura de
 * relance, que e a razao de existir de um farol.
 *
 * O estado nao passa a depender so da cor por causa disso: a bola carrega o
 * rotulo em aria-label e em title, entao leitor de tela e quem passa o mouse
 * recebem a palavra; a legenda logo abaixo da tabela associa cada bola ao nome
 * dela; e as quatro cores tem luminancias distintas, nao so matizes distintas. */
const FAROIS = { verde: "no prazo", laranja: "atenção", vermelho: "risco", cinza: "parado" };

function farol(nivel, texto) {
  if (!nivel) return "";
  const rotulo = texto ?? FAROIS[nivel] ?? nivel;
  /* O farol nao depende de cor: cada nivel tem forma propria e o nome escrito ao
     lado, na propria linha. Quem nao distingue verde de laranja le a palavra e
     a forma, e a legenda deixa de ser obrigatoria para entender a tabela. */
  return `<span class="farol"><span class="farol-bola farol-${esc(nivel)}" aria-hidden="true"></span><span class="farol-texto">${esc(rotulo)}</span></span>`;
}

/** Legenda de verdade: cada bola ao lado do nome dela. Uma lista de nomes sem as
 *  bolas nao associa coisa nenhuma, e era o que a linha anterior fazia. */
function legendaFarol() {
  const itens = Object.entries(FAROIS)
    .map(
      ([nivel, rotulo]) =>
        `<span class="legenda-farol"><span class="farol-bola farol-${nivel}" aria-hidden="true"></span>${esc(rotulo)}</span>`,
    )
    .join("");
  return `<p class="legenda legenda-faroeis">${itens}</p>`;
}

function painelConselho(env, insightOnePage, atual) {
  if (!env)
    return `<section class="painel" role="tabpanel" data-alvo="conselho" aria-labelledby="aba-conselho" hidden>
      <p class="vazio">Nenhum roadmap de conselho publicado ainda.</p>
    </section>`;

  const itens = env.itens ?? [];
  const slides = (env.meta?.marcos ?? [])
    .map((m) => {
      const lista = itens.filter((i) => (i.payload ?? {}).estadoNnl === m.estado);
      /* As colunas de completude e risco so aparecem no marco que as tem. O Now
         e entrega feita: coluna de completude ali seria uma coluna de cem por
         cento, que nao informa nada. */
      const temFarol = lista.some((i) => (i.payload ?? {}).farol);
      const temCompletude = lista.some((i) => (i.payload ?? {}).completude);
      const temRisco = lista.some((i) => (i.payload ?? {}).risco);
      const linhas = lista
        .map((i, n) => {
          const p = i.payload ?? {};
          const cortado = p.destaque === "cortado" ? " cortado" : "";
          return `<tr class="slide-linha${cortado}">
            <td class="slide-num">${n + 1}</td>
            <td class="slide-entrega">
              <b>${esc(i.texto)}</b>
              ${p.descricao ? `<span class="slide-desc">${esc(p.descricao)}</span>` : ""}
              ${p.nota ? `<span class="slide-nota">${esc(p.nota)}</span>` : ""}
            </td>
            ${temFarol ? `<td class="slide-farol">${farol(p.farol, p.farolTexto)}</td>` : ""}
            ${temCompletude ? `<td class="slide-completude">${p.completude ? esc(p.completude) : ""}</td>` : ""}
            ${temRisco ? `<td class="slide-risco">${p.risco ? esc(p.risco) : ""}</td>` : ""}
          </tr>`;
        })
        .join("");
      const cartoes = linhas
        ? `<div class="rolagem"><table class="slide-tabela">
            <thead><tr>
              <th class="slide-num" aria-label="Ordem"></th>
              <th>Entrega</th>
              ${temFarol ? "<th>Farol</th>" : ""}
              ${temCompletude ? "<th>Completude</th>" : ""}
              ${temRisco ? "<th>Risco</th>" : ""}
            </tr></thead>
            <tbody>${linhas}</tbody>
          </table></div>`
        : "";
      return `<section class="slide slide-${esc(m.estado)}">
        <header class="slide-faixa">
          <span class="slide-rotulo">${esc(m.rotulo ?? m.estado)}</span>
          ${m.selo ? `<span class="slide-selo">${esc(m.selo)}</span>` : ""}
          <span class="slide-marco">${esc(m.titulo ?? "")}</span>
          ${m.data ? `<span class="slide-data">${esc(m.data)}</span>` : ""}
        </header>
        ${cartoes || `<p class="vazio">Nenhum item neste marco.</p>`}
        ${temFarol ? legendaFarol() : ""}
      </section>`;
    })
    .join("");

  return `<section class="painel" role="tabpanel" data-alvo="conselho" aria-labelledby="aba-conselho" hidden>
    ${
      /* A cadencia do Conselho e mensal, e a do one page e semanal. Sem este aviso,
         trocar de versao e ver a mesma aba parece defeito, e ja pareceu. Ele sai
         nas versoes antigas: versao publicada e imutavel, e nao ganha aviso novo
         depois do fato. */
      atual
        ? `<div class="aviso-versao"><b>Conselho</b><span>Este roadmap atualiza uma vez por mes. Versao nova de one page nao muda esta aba, e por isso duas versoes seguidas mostram a mesma leitura.</span></div>`
        : ""
    }
    ${(() => {
      /* O headline do Conselho e o mesmo do one page. Herdar em vez de copiar
         impede que os dois divirjam na semana em que alguem editar so um. O
         envelope do Conselho pode sobrescrever, e ai a divergencia e escolha. */
      const tese = env.insight || insightOnePage;
      return tese ? `<div class="bloco insight-cerca"><p class="insight">${esc(tese)}</p></div>` : "";
    })()}
    ${slides}
    ${env.body_md ? blocoProsa(md(env.body_md)) : ""}
  </section>`;
}

function painelRoadmap(env) {
  if (!env)
    return `<section class="painel" role="tabpanel" data-alvo="roadmap" aria-labelledby="aba-roadmap" hidden>
      <p class="vazio">Nenhum roadmap publicado ainda.</p>
    </section>`;
  return `<section class="painel" role="tabpanel" data-alvo="roadmap" aria-labelledby="aba-roadmap" hidden>
    ${env.insight ? `<div class="bloco insight-cerca"><p class="insight">${esc(env.insight)}</p></div>` : ""}
    <div class="bloco">
      <h2>Roadmap, corte detalhado${env.meta?.granularidade ? `, por ${esc(env.meta.granularidade)}` : ""}</h2>
      ${
        /* `meta.detalhado_pendente` segura a grade detalhada enquanto o corte
           enxuto e o que esta em discussao. O enxuto continua saindo dos mesmos
           itens; so a leitura detalhada fica declarada como pendente. */
        env.meta?.detalhado_pendente
          ? `<p class="vazio">${esc(env.meta.detalhado_pendente)}</p>`
          : grade(env, true)
      }
    </div>
    ${estacionamento(env.itens ?? [], env.meta?.estacionamento_subtitulo)}
    ${blocoProsa(md(env.body_md ?? ""))}
  </section>`;
}

// ---------------------------------------------------------------------------
// cadeia de versoes
// ---------------------------------------------------------------------------

const trilhaAnterior = (tipo) => {
  const t = anterior[tipo] ?? {};
  const historico = Array.isArray(t.historico) ? t.historico : [];
  const atual = t.atual ?? null;
  return { historico, atual, versao: atual?.versao ?? historico.at(-1)?.versao ?? 0 };
};

const antesOnePage = trilhaAnterior("one_page");
const antesRoadmap = trilhaAnterior("roadmap");
const antesConselho = trilhaAnterior("conselho");
/* --data recarimba com a data da versao que esta sendo corrigida. Sem ela, a
   correcao de uma versao publicada sairia datada do dia da correcao, e o
   contador anda pelo ciclo, nao pelo ajuste de texto. */
const agora = opts.data ? new Date(opts.data) : new Date();

// Sem --roadmap, o roadmap nao mudou: reaproveita o publicado e o contador nao anda.
const roadmapAtual = novoRoadmap
  ? { versao: antesRoadmap.versao + 1, publicado_em: agora.toISOString(), envelope: novoRoadmap }
  : antesRoadmap.atual;

if (!roadmapAtual && !novoRoadmap) {
  console.error("[render] aviso: nenhum roadmap, nem novo nem anterior. A aba de roadmap vai declarar a ausencia.");
}

// O apontamento nao e formalidade: sem ele a leitura cai no roadmap mais recente,
// e publicar um roadmap novo mudaria a grade de um documento ja publicado.
const versaoRoadmapApontada = novoOnePage.meta?.roadmapVersao ?? roadmapAtual?.versao ?? null;
/* No rascunho o roadmap publicado continua sendo o anterior, entao apontar para
   ele e o certo, e o aviso seria falso. Ele volta a valer na promocao. */
const versaoRoadmapEsperada = rascunho ? antesRoadmap.versao : roadmapAtual?.versao;
if (roadmapAtual && versaoRoadmapApontada !== versaoRoadmapEsperada) {
  console.error(
    `[render] aviso: o one page aponta meta.roadmapVersao ${versaoRoadmapApontada}, e o esperado aqui e v${versaoRoadmapEsperada}.`,
  );
}

// Mesma regra do roadmap: sem --conselho ele nao mudou, e o contador nao anda.
const conselhoAtual = novoConselho
  ? { versao: antesConselho.versao + 1, publicado_em: agora.toISOString(), envelope: novoConselho }
  : antesConselho.atual;

/** Copia do roadmap projetado, dentro da versao. E o que congela a projecao. */
const projetado = roadmapAtual
  ? { ...JSON.parse(JSON.stringify(roadmapAtual.envelope)), __versao: roadmapAtual.versao }
  : null;

const projetadoConselho = conselhoAtual
  ? { ...JSON.parse(JSON.stringify(conselhoAtual.envelope)), __versao: conselhoAtual.versao }
  : null;

const onePageAtual = {
  versao: antesOnePage.versao + 1,
  publicado_em: agora.toISOString(),
  envelope: novoOnePage,
  roadmap_projetado: projetado,
  conselho_projetado: projetadoConselho,
};

const cadeia = {
  one_page: {
    atual: onePageAtual,
    historico: [...antesOnePage.historico, ...(antesOnePage.atual ? [antesOnePage.atual] : [])],
  },
  roadmap: {
    atual: roadmapAtual,
    historico: novoRoadmap
      ? [...antesRoadmap.historico, ...(antesRoadmap.atual ? [antesRoadmap.atual] : [])]
      : antesRoadmap.historico,
  },
  conselho: {
    atual: conselhoAtual,
    historico: novoConselho
      ? [...antesConselho.historico, ...(antesConselho.atual ? [antesConselho.atual] : [])]
      : antesConselho.historico,
  },
};

// Da mais nova para a mais antiga: quem abre quer a de agora.
const versoes = [cadeia.one_page.atual, ...cadeia.one_page.historico].sort((a, b) => b.versao - a.versao);

const blocos = versoes
  .map((v) => {
    const env = v.envelope ?? v;
    const rm = v.roadmap_projetado ?? projetado;
    const porSlug = serieDeLeituras(
      env,
      cadeia.one_page.historico.filter((h) => h.versao < v.versao),
    );
    const antiga = v.versao !== onePageAtual.versao;
    return `  <div class="versao" data-versao="${v.versao}"${antiga ? " hidden" : ""}>
    ${antiga ? `<div class="aviso-versao"><b>v${v.versao}</b><span>Voce esta lendo uma versao anterior, publicada em ${data(v.publicado_em)}. Ela e imutavel, e mostra o roadmap que projetou na epoca.</span></div>` : ""}
    ${!antiga && rascunho ? `<div class="aviso-versao"><b>Rascunho</b><span>Texto em revisao, ainda nao promovido a versao. A ultima versao publicada e a v${antesOnePage.versao}, e ela continua no seletor, intacta.</span></div>` : ""}
    ${painelOnePage(env, rm, porSlug)}
    ${painelConselho(v.conselho_projetado ?? projetadoConselho, env.insight, !antiga)}
    ${painelRoadmap(rm)}
  </div>`;
  })
  .join("\n");

const opcoes = versoes
  .map((v) => {
    /* O rascunho nao se anuncia como numero: quem abre o seletor tem que ver de
       primeira que aquele bloco ainda nao e versao. */
    const rotulo =
      rascunho && v.versao === onePageAtual.versao ? "rascunho" : `v${v.versao}`;
    return `<option value="${v.versao}">${rotulo} · ${data(v.publicado_em)}</option>`;
  })
  .join("");

/* O que vai para o bloco gdp-envelopes. No rascunho, `atual` continua sendo a
   versao publicada e o texto novo mora em `rascunho`: e isso que faz a promocao
   da semana seguinte sair com o numero certo, e que impede dois rascunhos
   seguidos de consumirem dois numeros. */
const trilhaGravada = (antes, novoAtual, houveNovo) =>
  rascunho
    ? {
        atual: antes.atual,
        historico: antes.historico,
        ...(houveNovo && novoAtual !== antes.atual ? { rascunho: novoAtual } : {}),
      }
    : null;

const cadeiaGravada = rascunho
  ? {
      one_page: trilhaGravada(antesOnePage, onePageAtual, true),
      roadmap: trilhaGravada(antesRoadmap, roadmapAtual, !!novoRoadmap),
      conselho: trilhaGravada(antesConselho, conselhoAtual, !!novoConselho),
    }
  : cadeia;

const periodo = novoOnePage.year && novoOnePage.quarter ? `${novoOnePage.year} Q${novoOnePage.quarter}` : "";

const html = modelo
  .replace("__TITULO__", esc(opts.titulo || "One Page Guia do Paciente"))
  .replace("__ESTILO__", `${tema}\n\n${motor}`)
  .replace("__SIMBOLO__", simbolo)
  .replace("__OPCOES__", opcoes)
  .replace("__PERIODO__", esc(periodo))
  .replace("__VERSOES__", blocos)
  .replace("__PUBLICADO_EM__", data(agora))
  .replace("__ENVELOPES__", JSON.stringify(cadeiaGravada, null, 2).replace(/<\//g, "<\\/"));

mkdirSync(dirname(saida), { recursive: true });
writeFileSync(saida, html, "utf8");

console.log(`[render] ${saida}`);
if (rascunho)
  console.log(
    `[render] RASCUNHO: sobe como rascunho, e a cadeia gravada continua em v${antesOnePage.versao}.` +
      " Promover e rodar de novo sem --rascunho.",
  );
console.log(
  `[render] one page ${rascunho ? "rascunho (sobre v" + antesOnePage.versao + ")" : "v" + onePageAtual.versao}` +
    `, roadmap v${roadmapAtual?.versao ?? "nenhum"}${novoRoadmap ? "" : " (inalterado)"}` +
    `, conselho v${conselhoAtual?.versao ?? "nenhum"}${novoConselho ? "" : " (inalterado)"}`,
);
console.log(
  `[render] label sugerido: "${rascunho ? "rascunho " + data(agora) + " · sobre " : ""}one page v${rascunho ? antesOnePage.versao : onePageAtual.versao} · roadmap v${roadmapAtual?.versao ?? 0} · conselho v${conselhoAtual?.versao ?? 0}"`,
);
console.log(`[render] ${versoes.length} versao(oes) na pagina, ${(html.length / 1024).toFixed(0)} KB`);
