"""Gera um .pptx no KV do Guia do Paciente a partir de um envelope JSON.

    python gerar_deck.py envelope.json [saida.pptx]

O envelope lista slides, cada um com um `layout` do catálogo abaixo. Toda decisão de
identidade (fontes, paletas, mosaicos, fotos, telas) mora aqui, para que o deck saia
igual ao brand book de abril/2026 e ao site, sem depender de quem monta.

Catálogo do brand book: capa, secao, foto_texto, editorial, passos, cards, perfis,
produto, numeros, vidro, topicos, fecho. Das peças aprovadas (out/2026): chamada,
moldura, hero, passos_lista, beneficios, assinatura. Tech e B2B: ecossistema,
arquitetura, blocos, duas_colunas, solucoes, telas, diferenciais. Campos em
../referencia/layouts.md. `rodape` no envelope põe a linha de confidencialidade.

Marcação de texto: **forte** vira peso forte; ==destaque== vira a cor de destaque do
fundo (lima no escuro e nos títulos grandes, amarelo no laranja).
"""
import json
import math
import os
import re
import sys

from lxml import etree
from PIL import Image, ImageFont
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.dml import MSO_LINE_DASH_STYLE
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Emu, Pt

AQUI = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.normpath(os.path.join(AQUI, '..', 'assets'))

W, H, M = 13.333, 7.5, 0.65

# ---------------------------------------------------------------- identidade

# Fontes do brand book. Os pesos estáticos entram pelo nome de família que o
# PowerPoint enxerga (name ID 1 do arquivo), não por atributo de peso.
QUARK = 'GC Quark'                      # display: capa, palavras de seção, números
INTER = 'Inter Tight'                   # corpo e interface
INTER_L = 'Inter Tight Light'
INTER_M = 'Inter Tight Medium'          # títulos, como no site
INTER_SB = 'Inter Tight SemiBold'
PLAYFAIR = 'Playfair Display'           # manchete editorial pontual
PLAYFAIR_SB = 'Playfair Display SemiBold'

NAVY = '171B33'
NAVY_2 = '14152A'
LIMA = '9FC418'          # lima do site; A1C518 no brand book
AMARELO = 'F7EC3D'
LARANJA = 'E45811'
LARANJA_2 = 'EF8022'
PAPEL = 'F5F4F2'         # fundo do site
BRANCO = 'FFFFFF'
CINZA = '6B6B6B'

# Famílias de mosaico, tiradas das fills do PDF do brand book (págs. 1, 8, 10, 12, 20).
FAMILIAS = {
    'multicor': ['1A8D56', '4BA04F', '067571', '1A5786', '1E3666', '5A296F', '9F2D5E',
                 'E45811', 'EF8022', 'FFFFFF'],
    'verde': ['171A32', '0D4924', '0F7D36', '4FAD3B', 'C4CC03', 'FFFFFF'],
    'quente': ['171B33', 'F8B637', 'DB7C26', 'D95729', 'C33026', 'FFFFFF'],
    'azul': ['14152A', '24366F', '2F62AC', 'A1C518', 'CDCCCC', 'FFFFFF'],
    'navy': ['171B33', '171B33', 'FFFFFF'],
}
# Faixa e contorno da palavra das páginas "cores" do brand book (8, 10, 12, 14).
FUNDO_SECAO = {'verde': ('4FAD3B', 'FFFFFF'), 'quente': ('F7B537', 'FFFFFF'),
               'azul': ('14152A', '8A8FA8'), 'multicor': ('FFFFFF', 'EF8022'),
               'navy': ('14152A', '8A8FA8')}
TINTA = '041335'         # cor do GC Quark na capa e no fecho do brand book

# Peças aprovadas da campanha (out/2026): ampliam a paleta do brand book.
VERDE_TITULO = '004B24'  # título sobre branco nas peças ("Tem receita na mão")
ROXO = '5B296E'          # barras de benefício e mosaico roxo+laranja
LARANJA_A = 'E55811'     # moldura e rodapé laranja das peças
LARANJA_A2 = 'EE8021'
INTER_XB = 'Inter Tight ExtraBold'   # o "guia do paciente" gigante do e-mail
PAINEL = {'laranja': LARANJA_A, 'navy': NAVY, 'roxo': ROXO, 'verde': VERDE_TITULO, 'lima': LIMA}
MOLDURA = {'lima': LIMA, 'laranja': LARANJA_A, 'roxo': ROXO, 'verde': VERDE_TITULO, 'navy': NAVY}


def I(v):
    return Emu(int(round(v * 914400)))


def rgb(h):
    return RGBColor.from_string(h)


_BASE = [None]     # pasta do envelope, para caminhos relativos em qualquer componente


def asset(caminho, base=None):
    if os.path.isabs(caminho) and os.path.exists(caminho):
        return caminho
    for raiz in filter(None, [base, _BASE[0], ASSETS]):
        p = os.path.normpath(os.path.join(raiz, caminho))
        if os.path.exists(p):
            return p
    raise FileNotFoundError(caminho)


# ---------------------------------------------------------------- primitivas de forma

def _sem_linha(sh):
    sh.line.fill.background()
    return sh


def retangulo(sl, x, y, w, h, cor, alfa=None):
    sh = sl.shapes.add_shape(MSO_SHAPE.RECTANGLE, I(x), I(y), I(w), I(h))
    sh.fill.solid()
    sh.fill.fore_color.rgb = rgb(cor)
    if alfa is not None:
        set_alfa(sh, alfa)
    sh.shadow.inherit = False
    return _sem_linha(sh)


def arredondado(sl, x, y, w, h, raio, cor=None, borda=None, esp=1.0, alfa=None):
    sh = sl.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, I(x), I(y), I(w), I(h))
    sh.adjustments[0] = min(0.5, raio / min(w, h))
    if cor:
        sh.fill.solid()
        sh.fill.fore_color.rgb = rgb(cor)
        if alfa is not None:
            set_alfa(sh, alfa)
    else:
        sh.fill.background()
    if borda:
        sh.line.color.rgb = rgb(borda)
        sh.line.width = Pt(esp)
    else:
        sh.line.fill.background()
    sh.shadow.inherit = False
    return sh


def circulo(sl, x, y, d, cor=None, borda=None, esp=1.0):
    sh = sl.shapes.add_shape(MSO_SHAPE.OVAL, I(x), I(y), I(d), I(d))
    if cor:
        sh.fill.solid()
        sh.fill.fore_color.rgb = rgb(cor)
    else:
        sh.fill.background()
    if borda:
        sh.line.color.rgb = rgb(borda)
        sh.line.width = Pt(esp)
    else:
        sh.line.fill.background()
    sh.shadow.inherit = False
    return sh


def poligono(sl, pts, cor):
    """Polígono em polegadas absolutas. Usado nos arcos do mosaico."""
    fb = sl.shapes.build_freeform(I(pts[0][0]), I(pts[0][1]), scale=1.0)
    fb.add_line_segments([(I(x), I(y)) for x, y in pts[1:]], close=True)
    sh = fb.convert_to_shape()
    sh.fill.solid()
    sh.fill.fore_color.rgb = rgb(cor)
    sh.shadow.inherit = False
    return _sem_linha(sh)


def set_alfa(sh, alfa):
    clr = sh.fill._xPr.find(qn('a:solidFill')).find(qn('a:srgbClr'))
    for a in clr.findall(qn('a:alpha')):
        clr.remove(a)
    etree.SubElement(clr, qn('a:alpha')).set('val', str(int(alfa * 100000)))


def cantos(sh, w, h, tl=0, tr=0, br=0, bl=0):
    """Troca a geometria por um retângulo com raio próprio em cada canto.

    É o recurso que dá às fotos o canto único e grande do brand book (pág. 2 e 7).
    Funciona em forma e em imagem."""
    Wd, Hd = int(w * 914400), int(h * 914400)
    lim = min(Wd, Hd)
    r = [min(int(v * 914400), lim) for v in (tl, tr, br, bl)]
    p = []
    p.append(f'<a:moveTo><a:pt x="{r[0]}" y="0"/></a:moveTo>')
    p.append(f'<a:lnTo><a:pt x="{Wd - r[1]}" y="0"/></a:lnTo>')
    if r[1]:
        p.append(f'<a:arcTo wR="{r[1]}" hR="{r[1]}" stAng="16200000" swAng="5400000"/>')
    p.append(f'<a:lnTo><a:pt x="{Wd}" y="{Hd - r[2]}"/></a:lnTo>')
    if r[2]:
        p.append(f'<a:arcTo wR="{r[2]}" hR="{r[2]}" stAng="0" swAng="5400000"/>')
    p.append(f'<a:lnTo><a:pt x="{r[3]}" y="{Hd}"/></a:lnTo>')
    if r[3]:
        p.append(f'<a:arcTo wR="{r[3]}" hR="{r[3]}" stAng="5400000" swAng="5400000"/>')
    p.append(f'<a:lnTo><a:pt x="0" y="{r[0]}"/></a:lnTo>')
    if r[0]:
        p.append(f'<a:arcTo wR="{r[0]}" hR="{r[0]}" stAng="10800000" swAng="5400000"/>')
    p.append('<a:close/>')
    xml = ('<a:custGeom xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main">'
           '<a:avLst/><a:gdLst/><a:ahLst/><a:cxnLst/><a:rect l="0" t="0" r="r" b="b"/>'
           f'<a:pathLst><a:path w="{Wd}" h="{Hd}">{"".join(p)}</a:path></a:pathLst></a:custGeom>')
    spPr = sh._element.spPr
    velho = spPr.find(qn('a:prstGeom'))
    novo = etree.fromstring(xml)
    if velho is not None:
        velho.addprevious(novo)
        spPr.remove(velho)
    else:
        spPr.find(qn('a:xfrm')).addnext(novo)
    return sh


def sombra(sh, blur=0.35, dist=0.12, alfa=0.28):
    spPr = sh._element.spPr
    ef = etree.fromstring(
        '<a:effectLst xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main">'
        f'<a:outerShdw blurRad="{int(blur * 914400)}" dist="{int(dist * 914400)}" dir="5400000" '
        'algn="t" rotWithShape="0"><a:srgbClr val="000000">'
        f'<a:alpha val="{int(alfa * 100000)}"/></a:srgbClr></a:outerShdw></a:effectLst>')
    for antigo in spPr.findall(qn('a:effectLst')):
        spPr.remove(antigo)
    ln = spPr.find(qn('a:ln'))
    (ln.addnext(ef) if ln is not None else spPr.append(ef))
    return sh


def degrade(sh, cor='000000', de=0.0, ate=0.75, angulo=90):
    """Degradê vertical de transparência, para rótulo legível sobre foto."""
    spPr = sh._element.spPr
    for tag in ('a:solidFill', 'a:noFill', 'a:gradFill'):
        for e in spPr.findall(qn(tag)):
            spPr.remove(e)
    g = etree.fromstring(
        '<a:gradFill xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" rotWithShape="1">'
        '<a:gsLst>'
        f'<a:gs pos="0"><a:srgbClr val="{cor}"><a:alpha val="{int(de * 100000)}"/></a:srgbClr></a:gs>'
        f'<a:gs pos="100000"><a:srgbClr val="{cor}"><a:alpha val="{int(ate * 100000)}"/></a:srgbClr></a:gs>'
        f'</a:gsLst><a:lin ang="{angulo * 60000}" scaled="0"/></a:gradFill>')
    geom = spPr.find(qn('a:custGeom'))
    if geom is None:
        geom = spPr.find(qn('a:prstGeom'))
    geom.addnext(g)
    return sh


def seta(sl, x1, y1, x2, y2, cor, esp=1.5):
    ln = sl.shapes.add_connector(1, I(x1), I(y1), I(x2), I(y2))
    ln.line.color.rgb = rgb(cor)
    ln.line.width = Pt(esp)
    lnx = ln.line._get_or_add_ln()
    etree.SubElement(lnx, qn('a:tailEnd')).attrib.update({'type': 'arrow', 'w': 'med', 'len': 'med'})
    return ln


def linha(sl, x1, y1, x2, y2, cor, esp=0.75, alfa=None):
    ln = sl.shapes.add_connector(1, I(x1), I(y1), I(x2), I(y2))
    ln.line.color.rgb = rgb(cor)
    ln.line.width = Pt(esp)
    if alfa is not None:
        clr = ln.line._get_or_add_ln().find(qn('a:solidFill')).find(qn('a:srgbClr'))
        etree.SubElement(clr, qn('a:alpha')).set('val', str(int(alfa * 100000)))
    return ln


# ---------------------------------------------------------------- texto

_TOKENS = re.compile(r'(\*\*.+?\*\*|==.+?==)')


def _rpr(run, fonte, tam, cor, negrito=False, track=0.0, contorno=None, esp_contorno=1.0, alfa=None):
    f = run.font
    f.name = fonte
    f.size = Pt(tam)
    f.bold = negrito
    rPr = run._r.get_or_add_rPr()
    if track:
        rPr.set('spc', str(int(round(track * tam * 100))))
    if contorno:
        # letra vazada: só o traço, como as palavras gigantes do brand book
        ln = etree.Element(qn('a:ln'), w=str(int(esp_contorno * 12700)))
        sf = etree.SubElement(ln, qn('a:solidFill'))
        etree.SubElement(sf, qn('a:srgbClr')).set('val', contorno)
        rPr.insert(0, ln)
        ln.addnext(etree.Element(qn('a:noFill')))
    else:
        f.color.rgb = rgb(cor)
        if alfa is not None:
            clr = rPr.find(qn('a:solidFill')).find(qn('a:srgbClr'))
            etree.SubElement(clr, qn('a:alpha')).set('val', str(int(alfa * 100000)))


def texto(sl, x, y, w, h, conteudo, fonte=INTER, tam=14, cor=NAVY, destaque=LIMA,
          forte=None, alinh='l', ancora='t', entre=1.12, track=0.0, depois=0,
          contorno=None, esp_contorno=1.0, quebra=True, maiusc=False, alfa=None):
    """Caixa de texto com marcação **forte** e ==destaque==; '\\n' quebra parágrafo."""
    tb = sl.shapes.add_textbox(I(x), I(y), I(w), I(h))
    tf = tb.text_frame
    tf.word_wrap = quebra
    tf.auto_size = None
    for lado in ('margin_left', 'margin_right', 'margin_top', 'margin_bottom'):
        setattr(tf, lado, 0)
    tf.vertical_anchor = {'t': MSO_ANCHOR.TOP, 'm': MSO_ANCHOR.MIDDLE, 'b': MSO_ANCHOR.BOTTOM}[ancora]
    linhas = conteudo.split('\n') if isinstance(conteudo, str) else conteudo
    for i, ln in enumerate(linhas):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = {'l': PP_ALIGN.LEFT, 'c': PP_ALIGN.CENTER, 'r': PP_ALIGN.RIGHT}[alinh]
        p.line_spacing = entre
        if depois:
            p.space_after = Pt(depois)
        for pedaco in _TOKENS.split(ln):
            if not pedaco:
                continue
            fnt, neg, c = fonte, False, cor
            if pedaco.startswith('=='):
                pedaco, c = pedaco[2:-2], destaque
            if pedaco.startswith('**') and pedaco.endswith('**') and len(pedaco) > 4:
                pedaco = pedaco[2:-2]
                if forte:
                    fnt = forte
                elif fonte.startswith(INTER):
                    # negrito de verdade: a face Bold da família, não Light/Medium engrossada
                    fnt, neg = INTER, True
                else:
                    neg = True
            if maiusc:
                pedaco = pedaco.upper()
            r = p.add_run()
            r.text = pedaco
            _rpr(r, fnt, tam, c, neg, track, contorno, esp_contorno, alfa)
    return tb


def largura_texto(txt, fonte_arquivo, tam_pt):
    """Largura em polegadas, medida na fonte real quando ela está instalada."""
    for pasta in (os.path.expanduser('~/Library/Fonts'), '/Library/Fonts',
                  os.path.expanduser('~/.fonts'), '/usr/share/fonts'):
        p = os.path.join(pasta, fonte_arquivo)
        if os.path.exists(p):
            f = ImageFont.truetype(p, 200)
            return f.getlength(txt) / 200 * tam_pt / 72
    return len(txt) * 0.62 * tam_pt / 72


def etiqueta(sl, x, y, txt, cor=NAVY):
    """Pílula vazada em caixa-alta: "COMO FUNCIONA" do site."""
    tam = 11
    w = largura_texto(txt.upper(), 'InterTight-Regular.ttf', tam) * 1.04 + 0.5
    arredondado(sl, x, y, w, 0.40, 0.2, borda=cor, esp=0.9)
    texto(sl, x, y, w, 0.40, txt, tam=tam, cor=cor, alinh='c', ancora='m', maiusc=True, track=0.02)
    return w


def numero_pagina(sl, n, cor=NAVY):
    texto(sl, W - 1.15, H - 0.48, 0.6, 0.25, f'{n:02d}', fonte=QUARK, tam=10, cor=cor, alinh='r')


def palavra_vazada(sl, palavra, cor, y_base=None, x=-0.12, tam_max=260, esp=1.0, alt_frac=0.92):
    """Palavra gigante em GC Quark só com contorno, sangrando a borda."""
    larg = largura_texto(palavra, 'gc-quark.otf', 100) / 100
    tam = min(tam_max, (W + 0.3) / larg)
    alt = tam / 72
    y = (H if y_base is None else y_base) - alt * alt_frac
    texto(sl, x, y, W + 2, alt * 1.3, palavra, fonte=QUARK, tam=tam, contorno=cor,
          esp_contorno=esp, quebra=False, entre=0.9)
    return tam


def logo(sl, variante, x, y, w):
    p = os.path.join(ASSETS, 'logo', f'{variante}.png')
    with Image.open(p) as im:
        h = w * im.height / im.width
    sl.shapes.add_picture(p, I(x), I(y), I(w), I(h))
    return h


# ---------------------------------------------------------------- foto e telas

def foto(sl, caminho, x, y, w, h, foco=(0.5, 0.5), base=None, **raios):
    """Foto em modo cobrir, com foco e cantos próprios."""
    p = asset(caminho, base)
    pic = sl.shapes.add_picture(p, I(x), I(y), I(w), I(h))
    with Image.open(p) as im:
        ia = im.width / im.height
    fa = w / h
    if ia > fa:
        vis = fa / ia
        esq = min(max(foco[0] - vis / 2, 0), 1 - vis)
        pic.crop_left, pic.crop_right = esq, 1 - vis - esq
    else:
        vis = ia / fa
        topo = min(max(foco[1] - vis / 2, 0), 1 - vis)
        pic.crop_top, pic.crop_bottom = topo, 1 - vis - topo
    if any(raios.values()):
        cantos(pic, w, h, **raios)
    return pic


def notebook(sl, x, y, w, tela):
    """Notebook desenhado em forma nativa, com o print do site na tela."""
    h = w * 0.64
    corpo = arredondado(sl, x, y, w, h, 0.14, cor='1B1C22')
    sombra(corpo, blur=0.5, dist=0.2, alfa=0.35)
    b = w * 0.022
    sw, shh = w - 2 * b, h - 2 * b - w * 0.012
    with Image.open(asset(tela)) as im:
        ia = im.width / im.height
    if ia > sw / shh * 1.04:
        # print mais largo que a tela: cabe pela largura, nada some nas laterais
        retangulo(sl, x + b, y + b, sw, shh, BRANCO)
        foto(sl, tela, x + b, y + b, sw, sw / ia)
    else:
        foto(sl, tela, x + b, y + b, sw, shh, foco=(0.5, 0.0))
    circulo(sl, x + w / 2 - 0.025, y + b * 0.3, 0.05, cor='3A3B44')
    by = y + h
    base = poligono(sl, [(x - w * 0.07, by), (x + w * 1.07, by), (x + w * 1.04, by + w * 0.035),
                         (x - w * 0.04, by + w * 0.035)], 'C9CCD3')
    sombra(base, blur=0.3, dist=0.1, alfa=0.3)
    arredondado(sl, x + w * 0.42, by, w * 0.16, w * 0.012, 0.03, cor='A7ABB4')
    return h + w * 0.035


def celular(sl, x, y, w, tela):
    """Celular desenhado em forma nativa, com o print mobile do site na tela."""
    h = w * 2.05
    corpo = arredondado(sl, x, y, w, h, w * 0.17, cor='111216')
    sombra(corpo, blur=0.5, dist=0.2, alfa=0.4)
    b = w * 0.045
    sw, sh_ = w - 2 * b, h - 2 * b
    topo = sw * 0.10
    retangulo_tela = arredondado(sl, x + b, y + b, sw, sh_, w * 0.13, cor=PAPEL)
    retangulo_tela.shadow.inherit = False
    foto(sl, tela, x + b, y + b + topo, sw, sh_ - topo, foco=(0.5, 0.0),
         tl=0, tr=0, br=w * 0.13, bl=w * 0.13)
    arredondado(sl, x + w / 2 - w * 0.17, y + b + sw * 0.03, w * 0.34, w * 0.085, w * 0.04, cor='111216')
    return h


def barra_busca(sl, x, y, w, h=0.62):
    """Barra de busca do site: o gesto central do produto, como elemento de interface."""
    pill = arredondado(sl, x, y, w, h, h / 2, cor=BRANCO, borda=NAVY, esp=1.25)
    sombra(pill, blur=0.4, dist=0.12, alfa=0.25)
    d = h * 0.36
    circulo(sl, x + h * 0.38, y + h / 2 - d / 2 - 0.02, d, borda=NAVY, esp=1.5)
    linha(sl, x + h * 0.38 + d * 0.85, y + h / 2 + d * 0.32, x + h * 0.38 + d * 1.15,
          y + h / 2 + d * 0.62, NAVY, esp=1.75)
    bw = min(1.75, w * 0.36)
    texto(sl, x + h * 0.95, y, w - bw - h * 1.1, h, 'Digite o nome do medicamento…',
          tam=11, cor='8A8A8A', ancora='m', quebra=False)
    arredondado(sl, x + w - bw - 0.07, y + 0.07, bw, h - 0.14, (h - 0.14) / 2, cor=LARANJA_2)
    texto(sl, x + w - bw - 0.07, y + 0.07, bw, h - 0.14, 'BUSCAR AGORA  →', tam=10,
          fonte=INTER_SB, cor=BRANCO, alinh='c', ancora='m', track=0.02)


# ---------------------------------------------------------------- mosaico

# Os mosaicos NÃO são gerados. São os caminhos vetoriais do brand book, extraídos por
# extrair_mosaicos.py para assets/mosaicos/, com forma, cor e empilhamento originais.
# Aqui só se escolhe a composição, a escala (tamanho da célula) e a posição.
# Para recortar um trecho, desenhe o mosaico e cubra o resto com uma máscara da cor do
# fundo, que é como o próprio brand book faz nas páginas "cores".
MOSAICO_CEL_PT = 121.6
# A composição tem 842 pt de largura (6,92 células): esta célula faz ela cobrir o slide.
CEL = W * MOSAICO_CEL_PT / 842.0
_MOSAICOS = {}


def _composicao(nome):
    if nome not in _MOSAICOS:
        p = os.path.join(ASSETS, 'mosaicos', nome + '.json')
        if not os.path.exists(p):
            disp = sorted(f[:-5] for f in os.listdir(os.path.join(ASSETS, 'mosaicos')) if f.endswith('.json'))
            raise SystemExit(f'mosaico desconhecido: {nome}. Use um de: {", ".join(disp)}')
        _MOSAICOS[nome] = json.load(open(p, encoding='utf-8'))
    return _MOSAICOS[nome]


def nome_mosaico(d, padrao_capa=False):
    """Família -> composição do brand book. 'mosaico' no envelope escolhe direto."""
    if d.get('mosaico'):
        return d['mosaico']
    fam = d.get('familia', 'multicor')
    if fam == 'navy':
        return 'capa-navy'
    if padrao_capa and fam == 'multicor':
        return 'capa-multicor'
    return f'cores-{fam}'


def mosaico(sl, nome, x, y, cel):
    """Desenha a composição com a célula de `cel` polegadas e o canto em (x, y).
    Devolve (largura, altura) da composição inteira, em polegadas."""
    comp = _composicao(nome)
    k = cel / MOSAICO_CEL_PT * 914400          # pt do PDF -> EMU
    for f in comp['formas']:
        xs = [v for op in f['d'] for v in op[1::2]]
        ys = [v for op in f['d'] for v in op[2::2]]
        x0, y0 = min(xs), min(ys)
        wd, hd = max(1, int((max(xs) - x0) * k)), max(1, int((max(ys) - y0) * k))
        ox, oy = int(x * 914400 + x0 * k), int(y * 914400 + y0 * k)
        sh = sl.shapes.add_shape(MSO_SHAPE.RECTANGLE, Emu(ox), Emu(oy), Emu(wd), Emu(hd))
        sh.fill.solid()
        sh.fill.fore_color.rgb = rgb(f['cor'])
        # traço fino da mesma cor: fecha o fio de antisserrilhado entre formas vizinhas
        sh.line.color.rgb = rgb(f['cor'])
        sh.line.width = Pt(0.4)
        sh.shadow.inherit = False

        def pt(px, py):
            return f'<a:pt x="{int((px - x0) * k)}" y="{int((py - y0) * k)}"/>'
        cmds = []
        for op in f['d']:
            if op[0] == 'M':
                cmds.append(f'<a:moveTo>{pt(op[1], op[2])}</a:moveTo>')
            elif op[0] == 'L':
                cmds.append(f'<a:lnTo>{pt(op[1], op[2])}</a:lnTo>')
            elif op[0] == 'C':
                cmds.append('<a:cubicBezTo>' + pt(op[1], op[2]) + pt(op[3], op[4]) + pt(op[5], op[6])
                            + '</a:cubicBezTo>')
            elif op[0] == 'Z':
                cmds.append('<a:close/>')
        xml = ('<a:custGeom xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main">'
               '<a:avLst/><a:gdLst/><a:ahLst/><a:cxnLst/><a:rect l="0" t="0" r="r" b="b"/>'
               f'<a:pathLst><a:path w="{wd}" h="{hd}">{"".join(cmds)}</a:path></a:pathLst></a:custGeom>')
        spPr = sh._element.spPr
        velho = spPr.find(qn('a:prstGeom'))
        velho.addprevious(etree.fromstring(xml))
        spPr.remove(velho)
    return comp['largura'] / MOSAICO_CEL_PT * cel, comp['altura'] / MOSAICO_CEL_PT * cel


# ---------------------------------------------------------------- layouts

def fundo(sl, cor):
    f = sl.background.fill
    f.solid()
    f.fore_color.rgb = rgb(cor)


def L_capa(sl, d, ctx):
    """Capa do brand book: título em GC Quark, logo à direita, mosaico da pág. 1 embaixo."""
    fundo(sl, BRANCO)
    cel = CEL
    mosaico(sl, nome_mosaico(d, padrao_capa=True), 0, H - 2.5 * cel, cel)
    texto(sl, M, 0.3, 8.6, 2.3, d['titulo'], fonte=QUARK, tam=d.get('tam', 72), cor=TINTA,
          entre=0.88, track=-0.02, ancora='b')
    logo(sl, 'logo-navy', 9.75, 0.55, 2.6)
    meta = [v for v in (d.get('subtitulo'), d.get('data'), d.get('autor')) if v]
    if meta:
        texto(sl, 10.5, 1.5, 2.55, 1.1, '\n'.join(meta), tam=11, cor=TINTA, entre=1.25)


def L_secao(sl, d, ctx):
    """Páginas "cores" do brand book: mosaico em 2,5 linhas, faixa lisa, palavra vazada."""
    fam = d.get('familia', 'verde')
    cor, contorno = FUNDO_SECAO.get(fam, FUNDO_SECAO['verde'])
    fundo(sl, cor)
    cel = CEL
    mosaico(sl, nome_mosaico(d), 0, -3.5 / MOSAICO_CEL_PT * cel, cel)
    faixa = 2.5 * cel
    retangulo(sl, -0.1, faixa, W + 0.2, H - faixa + 0.1, cor)     # máscara, como no PDF
    tc = BRANCO if cor == '14152A' else NAVY
    titulo = d.get('titulo', '')
    if d.get('numero'):
        titulo = f"{d['numero']}   {titulo}"
    texto(sl, M, faixa + 0.2, 10, 0.4, titulo, fonte=INTER_M, tam=15, cor=tc, track=-0.01)
    palavra_vazada(sl, d.get('palavra', d.get('titulo', '')).lower(), contorno, tam_max=168)
    ctx['cor_num'] = tc


def L_foto_texto(sl, d, ctx):
    fundo(sl, BRANCO)
    esq = d.get('lado', 'esquerda') == 'esquerda'
    fw = 6.0
    if esq:
        foto(sl, d['foto'], 0, 0, fw, H, foco=tuple(d.get('foco', (0.5, 0.5))), base=ctx['base'], br=2.9)
        tx = fw + 0.75
    else:
        foto(sl, d['foto'], W - fw, 0, fw, H, foco=tuple(d.get('foco', (0.5, 0.5))), base=ctx['base'], bl=2.9)
        tx = M
    tw = W - fw - 0.75 - M
    y = 1.15
    if d.get('palavra'):
        palavra_vazada(sl, d['palavra'], NAVY, y_base=1.95, tam_max=150, esp=0.9, alt_frac=0.78)
        y = 2.25
    if d.get('etiqueta'):
        etiqueta(sl, tx, y, d['etiqueta'])
        y += 0.65
    texto(sl, tx, y, tw, 1.9, d['titulo'], fonte=INTER_M, tam=d.get('tam', 32), entre=1.02,
          track=-0.03, forte=INTER_SB, destaque=d.get('destaque', LIMA), ancora='t')
    y += 0.55 * len(d['titulo']) / 30 * (d.get('tam', 32) / 32) + 0.9
    y = max(y, 3.4 if not d.get('palavra') else 4.3)
    if d.get('texto'):
        texto(sl, tx, y, tw, 1.6, d['texto'], tam=14.5, entre=1.3, forte=INTER_SB)
        y += 1.35
    for item in d.get('itens', []):
        circulo(sl, tx, y + 0.09, 0.13, cor=LIMA)
        texto(sl, tx + 0.32, y, tw - 0.32, 0.45, item, tam=13.5, entre=1.2, forte=INTER_SB)
        y += 0.46


def L_editorial(sl, d, ctx):
    """Navy com Playfair à esquerda e as três colunas da direita do mosaico."""
    fundo(sl, NAVY)
    cel = CEL
    mosaico(sl, nome_mosaico(d, padrao_capa=True), 0, H - 3 * cel, cel)
    corte = 481.0 / MOSAICO_CEL_PT * cel      # divisa das três últimas colunas no PDF
    retangulo(sl, -0.1, -0.1, corte + 0.1, H + 0.2, NAVY)          # máscara
    x = M
    if d.get('seta', True):
        texto(sl, x, 1.4, 0.6, 0.8, '↓', tam=34, cor=BRANCO, fonte=INTER_L)
        x += 0.7
    texto(sl, x, 1.35, corte - x - 0.45, 3.6, d['frase'], fonte=PLAYFAIR, tam=d.get('tam', 40),
          cor=BRANCO, entre=1.0, forte=PLAYFAIR_SB, destaque=LIMA)
    if d.get('apoio'):
        texto(sl, x, 5.45, corte - x - 0.6, 1.2, d['apoio'], tam=14, cor=BRANCO, alfa=0.8, entre=1.3)
    ctx['cor_num'] = BRANCO


def L_passos(sl, d, ctx):
    fundo(sl, PAPEL)
    if d.get('etiqueta'):
        etiqueta(sl, M, 0.55, d['etiqueta'])
    texto(sl, M, 1.12, W - 2 * M, 0.9, d['titulo'], fonte=INTER_L, tam=38, track=-0.03,
          forte=INTER_SB, destaque=LIMA)
    ps = d['passos']
    n = len(ps)
    gap = 0.2
    cw = (W - 2 * M - gap * (n - 1)) / n
    y, ch = 2.45, 4.45
    alvo = d.get('destaque', n - 1)
    for i, p in enumerate(ps):
        x = M + i * (cw + gap)
        on = i == alvo
        card = arredondado(sl, x, y, cw, ch, 0.28, cor=BRANCO, borda=LIMA if on else None, esp=2.25)
        sombra(card, blur=0.25, dist=0.04, alfa=0.08)
        d0 = 0.92
        circulo(sl, x + 0.22, y + 0.25, d0, cor=NAVY if on else BRANCO, borda=None if on else LIMA, esp=1.75)
        texto(sl, x + 0.22, y + 0.25, d0, d0, str(i + 1), fonte=QUARK, tam=26,
              cor=BRANCO if on else NAVY, alinh='c', ancora='m')
        circulo(sl, x + 0.14, y + 0.17, 0.3, cor=LIMA)
        texto(sl, x + 0.14, y + 0.17, 0.3, 0.3, str(i + 1), fonte=INTER_SB, tam=10, alinh='c', ancora='m')
        if i < n - 1:
            seta(sl, x + 0.22 + d0 + 0.25, y + 0.25 + d0 / 2, x + cw - 0.22, y + 0.25 + d0 / 2, LIMA, 1.75)
        arredondado(sl, x + 0.14, y + 1.5, cw - 0.28, ch - 1.64, 0.2, cor=PAPEL)
        tt = 16.5 if n <= 4 else 15.5
        texto(sl, x + 0.3, y + 1.72, cw - 0.6, 0.8, p['titulo'], fonte=INTER_SB, tam=tt, entre=1.05)
        texto(sl, x + 0.3, y + 2.5, cw - 0.6, 1.8, p.get('texto', ''), tam=12.5 if n <= 4 else 11.5, entre=1.25)


def L_cards(sl, d, ctx):
    cor = d.get('fundo', LARANJA)
    fundo(sl, cor)
    texto(sl, M, 0.6, W - 2 * M, 1.0, d['titulo'], fonte=INTER_L, tam=38, cor=BRANCO, track=-0.03,
          forte=INTER_SB, destaque=AMARELO)
    cs = d['cards']
    n = len(cs)
    gap = 0.22
    cw = (W - 2 * M - gap * (n - 1)) / n
    y, ch = 1.95, 4.95
    for i, c in enumerate(cs):
        x = M + i * (cw + gap)
        arredondado(sl, x, y, cw, ch, 0.3, cor=BRANCO)
        fw, fh = min(2.45, cw * 0.62), 2.05
        if c.get('foto'):
            fundo_foto = retangulo(sl, x, y, fw + 0.22, fh + 0.22, LARANJA_2)
            cantos(fundo_foto, fw + 0.22, fh + 0.22, tl=0.3, br=1.25)
            foto(sl, c['foto'], x, y, fw, fh, foco=tuple(c.get('foco', (0.5, 0.4))), base=ctx['base'],
                 tl=0.3, br=1.1)
            ty = y + fh + 0.45
        else:
            ty = y + 0.45
        texto(sl, x + 0.38, ty, cw - 0.76, 0.9, c['titulo'], fonte=INTER_SB, tam=18.5, entre=1.05)
        texto(sl, x + 0.38, ty + 0.85, cw - 0.76, ch - (ty - y) - 1.0, c.get('texto', ''), tam=12.5, entre=1.3)
    ctx['cor_num'] = BRANCO


def L_perfis(sl, d, ctx):
    fundo(sl, BRANCO)
    if d.get('etiqueta'):
        etiqueta(sl, M, 0.5, d['etiqueta'])
    texto(sl, M, 1.05, 9, 1.4, d['titulo'], fonte=INTER_L, tam=36, entre=1.0, track=-0.03,
          forte=INTER_SB, destaque=LIMA)
    ps = d['perfis']
    n = len(ps)
    gap = 0.3
    cw = (W - 2 * M - gap * (n - 1)) / n
    y, ch = 2.62, 4.4
    alvo = d.get('destaque')
    for i, p in enumerate(ps):
        x = M + i * (cw + gap)
        on = i == alvo
        if on:
            arredondado(sl, x - 0.1, y - 0.1, cw + 0.2, ch + 0.2, 0.3, cor=LIMA)
        foto(sl, p['foto'], x, y, cw, ch, foco=tuple(p.get('foco', (0.5, 0.4))), base=ctx['base'],
             tl=0.2, tr=0.2, br=0.2, bl=0.2)
        if on:
            ph = 1.95
            painel = arredondado(sl, x + 0.12, y + ch - ph - 0.12, cw - 0.24, ph, 0.18, cor=BRANCO, alfa=0.88)
            texto(sl, x + 0.3, y + ch - ph + 0.05, cw - 0.6, 0.8, p['rotulo'], fonte=INTER_SB, tam=14.5,
                  entre=1.05)
            texto(sl, x + 0.3, y + ch - ph + 0.85, cw - 0.6, 1.0, p.get('texto', ''), tam=11, entre=1.25)
        else:
            g = retangulo(sl, x, y + ch * 0.45, cw, ch * 0.55, '000000')
            cantos(g, cw, ch * 0.55, br=0.2, bl=0.2)
            degrade(g, '000000', 0.0, 0.78)
            texto(sl, x + 0.25, y + ch - 1.0, cw - 0.5, 0.8, p['rotulo'], fonte=INTER_M, tam=16,
                  cor=BRANCO, ancora='b', entre=1.05)


def L_produto(sl, d, ctx):
    """Produto em notebook e celular com o site. tom 'claro' (padrão): branco com grade
    cinza e pontos laranja. tom 'navy': o mesmo sobre navy."""
    escuro = d.get('tom', 'claro') == 'navy'
    fundo(sl, NAVY if escuro else BRANCO)
    nos = d.get('nos', [(6, 1), (12, 7), (6, 6)])
    if escuro:
        grade_tech(sl, nos=nos)
    else:
        grade_tech(sl, cor='C9CCD3', alfa=0.4, nos=nos, cor_no=LARANJA_A)
    tc = BRANCO if escuro else NAVY
    ac = LIMA if escuro else LARANJA_A
    tw = 5.0
    y = 0.95
    if d.get('etiqueta'):
        etiqueta(sl, M, y, d['etiqueta'], cor=tc)
        y += 0.68
    texto(sl, M, y, tw, 2.1, d['titulo'], fonte=INTER_M, tam=d.get('tam', 32), cor=tc, entre=1.02,
          track=-0.03, forte=INTER_SB, destaque=LIMA)
    y += 2.1
    if d.get('texto'):
        texto(sl, M, y, tw, 1.3, d['texto'], tam=14, cor=tc, alfa=0.82 if escuro else None, entre=1.3)
        y += 1.25
    for item in d.get('itens', []):
        circulo(sl, M, y + 0.06, 0.2, borda=ac, esp=1.25)
        texto(sl, M, y + 0.06, 0.2, 0.2, '✓', tam=8, cor=ac, alinh='c', ancora='m')
        texto(sl, M + 0.36, y, tw - 0.36, 0.42, item, tam=13, cor=tc, entre=1.15, forte=INTER_SB)
        y += 0.44
    disp = d.get('dispositivos', 'ambos')
    tela_d = d.get('tela_desktop', 'site/home-desktop.jpg')
    tela_m = d.get('tela_mobile', 'site/home-mobile.png')
    if disp in ('ambos', 'notebook'):
        notebook(sl, 6.25, 1.05, 6.3, tela_d)
    if disp in ('ambos', 'celular'):
        cx = 11.15 if disp == 'ambos' else 8.6
        celular(sl, cx, 2.75 if disp == 'ambos' else 0.9, 1.72 if disp == 'ambos' else 2.75, tela_m)
    if d.get('busca', True):
        barra_busca(sl, 5.75, 5.95, 5.0)
    ctx['cor_num'] = tc


def L_numeros(sl, d, ctx):
    fundo(sl, BRANCO)
    cel = CEL
    mosaico(sl, nome_mosaico(d), 0, H - 0.55 * cel, cel)      # só a primeira linha, sangrando
    ctx['cor_num'] = BRANCO
    aw = W - 2 * M
    y = 0.55
    if d.get('etiqueta'):
        etiqueta(sl, M, y, d['etiqueta'])
        y += 0.62
    texto(sl, M, y, aw, 1.5, d['titulo'], fonte=INTER_L, tam=34, entre=1.02, track=-0.03,
          forte=INTER_SB, destaque=LIMA)
    ns = d['numeros']
    n = len(ns)
    gap = 0.35
    cw = (aw - gap * (n - 1)) / n
    for i, v in enumerate(ns):
        x = M + i * (cw + gap)
        texto(sl, x, 2.35, cw, 1.2, v['valor'], fonte=QUARK, tam=d.get('tam_valor', 58), entre=0.9,
              cor=TINTA, ancora='b', quebra=False)
        retangulo(sl, x, 3.75, 0.7, 0.08, LIMA)
        texto(sl, x, 4.0, cw - 0.1, 1.2, v['rotulo'], tam=14, entre=1.3, forte=INTER_SB)
    if d.get('fonte'):
        texto(sl, M, 5.65, aw, 0.35, 'Fonte: ' + d['fonte'], tam=9.5, cor=CINZA, entre=1.2)


def L_vidro(sl, d, ctx):
    foto(sl, d['foto'], 0, 0, W, H, foco=tuple(d.get('foco', (0.5, 0.4))), base=ctx['base'])
    fam = FAMILIAS[d.get('familia', 'azul')]
    camadas = [c for c in fam if c not in ('FFFFFF',)][1:4]
    x, y, w0, h = M, H - 3.35, 5.6, 2.8
    for k, c in reversed(list(enumerate(camadas, start=1))):
        arredondado(sl, x, y, w0 + k * 0.95, h, 0.3, cor=c, alfa=0.62)
    arredondado(sl, x, y, w0, h, 0.3, cor=NAVY, alfa=0.82)
    logo(sl, 'logo-lima-branco', x + 0.4, y + 0.38, 1.9)
    texto(sl, x + 0.4, y + 1.2, w0 - 0.8, 0.6, d['titulo'], fonte=INTER_M, tam=20, cor=BRANCO,
          entre=1.05, track=-0.02, destaque=LIMA)
    if d.get('texto'):
        texto(sl, x + 0.4, y + 1.78, w0 - 0.8, 0.9, d['texto'], tam=12.5, cor=BRANCO, entre=1.3)
    ctx['cor_num'] = BRANCO


def L_topicos(sl, d, ctx):
    fundo(sl, PAPEL)
    lw = 5.0
    y = 0.95
    if d.get('etiqueta'):
        etiqueta(sl, M, y, d['etiqueta'])
        y += 0.68
    texto(sl, M, y, lw, 2.4, d['titulo'], fonte=INTER_M, tam=32, entre=1.02, track=-0.03,
          forte=INTER_SB, destaque=LIMA)
    if d.get('foto'):
        foto(sl, d['foto'], M, 3.75, lw, 3.1, foco=tuple(d.get('foco', (0.5, 0.5))), base=ctx['base'],
             tl=0.25, tr=1.3, br=0.25, bl=0.25)
    elif d.get('texto'):
        texto(sl, M, 3.9, lw, 2.5, d['texto'], tam=14.5, entre=1.3)
    px = M + lw + 0.6
    cor_p = PAINEL.get(d.get('painel', 'laranja'), d.get('painel', LARANJA_A))
    painel = retangulo(sl, px, 0, W - px, H, cor_p)
    cantos(painel, W - px, H, tl=0.6)
    num = LIMA if cor_p == NAVY else BRANCO
    ts = d['topicos']
    n = len(ts)
    passo = (H - 1.6) / n
    for i, t in enumerate(ts):
        ty = 0.85 + i * passo
        texto(sl, px + 0.6, ty - 0.05, 1.0, 0.8, f'{i + 1:02d}', fonte=QUARK, tam=30, cor=num)
        texto(sl, px + 1.7, ty, W - px - 2.4, 0.5, t['titulo'], fonte=INTER_SB, tam=18.5, cor=BRANCO, entre=1.05)
        texto(sl, px + 1.7, ty + 0.5, W - px - 2.4, passo - 0.7, t.get('texto', ''), tam=13, cor=BRANCO,
              alfa=0.92, entre=1.3)
        if i < n - 1:
            linha(sl, px + 0.6, ty + passo - 0.22, W - 0.7, ty + passo - 0.22, BRANCO, 0.5, alfa=0.35)
    ctx['cor_rodape'] = NAVY
    ctx['cor_num'] = BRANCO


def L_fecho(sl, d, ctx):
    """Pág. 20 do brand book: mosaico em cima, "Obrigado." em GC Quark, contato à direita."""
    fundo(sl, BRANCO)
    cel = CEL
    mosaico(sl, nome_mosaico({'familia': d.get('familia', 'navy'), 'mosaico': d.get('mosaico')},
                             padrao_capa=True), 0, -2.0 / MOSAICO_CEL_PT * cel, cel)
    corte = 2.5 * cel - 2.0 / MOSAICO_CEL_PT * cel
    retangulo(sl, -0.1, corte, W + 0.2, H - corte + 0.1, BRANCO)    # máscara
    texto(sl, M, corte + 0.15, 7.5, 1.3, d.get('palavra', 'Obrigado.'), fonte=QUARK, tam=72,
          cor=TINTA, track=-0.02, ancora='m')
    linhas = d.get('contato', [])
    if linhas:
        texto(sl, 8.6, corte + 0.35, 4.2, 1.5, '\n'.join(linhas), tam=13.5, entre=1.45, forte=INTER_SB,
              cor=TINTA)
    logo(sl, 'logo-navy', M, 6.55, 1.75)
    texto(sl, 8.6, 6.75, 4.2, 0.3, d.get('dominio', 'guiadopaciente.com.br'), tam=11, cor=CINZA)


# ---------------------------------------------------------------- peças aprovadas

def logo_dominio(sl, variante, x, y, w, cor=NAVY):
    """Logo com ".com.br" colado ao "paciente", como na assinatura das peças."""
    h = logo(sl, variante, x, y, w)
    em = h * 0.30                                # corpo do ".com.br" em polegadas
    texto(sl, x + w * 0.955, y + h * 0.895 - em * 0.93, w * 0.6, em * 1.3, '.com.br',
          fonte=INTER_M, tam=em * 72, cor=cor, entre=1.0, quebra=False)
    return h


def cta(sl, x, y, rotulo, cor=LIMA, tam=15):
    """Pílula de ação das peças: fundo lima, texto branco e seta."""
    w = largura_texto(rotulo + '  →', 'InterTight-Medium.ttf', tam) + 0.75
    h = tam / 72 * 2.3
    arredondado(sl, x, y, w, h, h / 2, cor=cor)
    texto(sl, x, y, w, h, rotulo + '  →', fonte=INTER_M, tam=tam, cor=BRANCO, alinh='c', ancora='m')
    return w, h


def numero_vazado(sl, x, y, n, d=0.56, cor=NAVY):
    circulo(sl, x, y, d, borda=cor, esp=1.1)
    texto(sl, x, y, d, d, str(n), fonte=INTER, tam=d * 34, cor=cor, alinh='c', ancora='m')


def _contorno(sh, cor, esp, alfa):
    sh.line.color.rgb = rgb(cor)
    sh.line.width = Pt(esp)
    clr = sh.line._get_or_add_ln().find(qn('a:solidFill')).find(qn('a:srgbClr'))
    etree.SubElement(clr, qn('a:alpha')).set('val', str(int(alfa * 100000)))


def linhas_construcao(sl, circulos=(), retas=(), cor='C9CCD3', esp=0.75, alfa=0.9):
    """Fios finos de círculos e retas da grade do mosaico, ao fundo (posts aprovados).
    Brancos sobre foto, cinza-claro sobre branco. Nunca na frente de texto."""
    for cx, cy, r in circulos:
        sh = sl.shapes.add_shape(MSO_SHAPE.OVAL, I(cx - r), I(cy - r), I(2 * r), I(2 * r))
        sh.fill.background()
        sh.shadow.inherit = False
        _contorno(sh, cor, esp, alfa)
    for x1, y1, x2, y2 in retas:
        linha(sl, x1, y1, x2, y2, cor, esp, alfa=alfa)


def qr(sl, x, y, w, url, legenda=None, cor_legenda=CINZA, legenda_esq=True):
    """Cartão branco com QR para o site e a chamada "Aponte a câmera"."""
    try:
        import io
        import segno
    except ImportError:
        print('aviso: instale segno para gerar o QR (pip install segno); QR omitido', file=sys.stderr)
        return
    cartao = arredondado(sl, x, y, w, w, w * 0.08, cor=BRANCO)
    sombra(cartao, blur=0.15, dist=0.03, alfa=0.12)
    buf = io.BytesIO()
    segno.make(url, error='m').save(buf, kind='png', scale=12, border=0, dark='#000000')
    buf.seek(0)
    m = w * 0.12
    sl.shapes.add_picture(buf, I(x + m), I(y + m), I(w - 2 * m), I(w - 2 * m))
    if legenda:
        lw = 2.4
        lx = x - lw - 0.2 if legenda_esq else x + w + 0.2
        texto(sl, lx, y, lw, w, legenda, tam=12.5, cor=cor_legenda, alinh='r' if legenda_esq else 'l',
              ancora='m', entre=1.15)


def play(sl, x, y, d, legenda=None):
    """Botão de vídeo das peças: círculo branco translúcido com triângulo."""
    arredondado(sl, x, y, d, d, d / 2, cor=BRANCO, alfa=0.3)
    t = sl.shapes.add_shape(MSO_SHAPE.ISOSCELES_TRIANGLE, I(x + d * 0.38), I(y + d * 0.3), I(d * 0.36), I(d * 0.4))
    t.rotation = 90
    t.fill.solid()
    t.fill.fore_color.rgb = rgb(BRANCO)
    t.line.fill.background()
    t.shadow.inherit = False
    if legenda:
        texto(sl, x + d + 0.25, y, 3.5, d, legenda, tam=14, cor=BRANCO, ancora='m', entre=1.15)


def L_chamada(sl, d, ctx):
    """Post aprovado "Tem receita na mão": título verde com contraste de peso, apoio em
    lima, foto com canto grande e o mosaico roxo+laranja no canto."""
    fundo(sl, BRANCO)
    fx = 6.9
    fw = W - fx
    cel = fw / 4
    linhas_construcao(sl, circulos=[(fx - cel, H, cel), (fx - 2 * cel, H, cel), (fx, H - cel, cel)],
                      retas=[(fx - cel, H - 2 * cel, fx - cel, H), (0, H - cel, fx, H - cel),
                             (fx - 2 * cel, H - 2 * cel, fx, H - 2 * cel)])
    foto(sl, d['foto'], fx, 0, fw, H, foco=tuple(d.get('foco', (0.5, 0.4))), base=ctx['base'], tl=0, tr=2.2)
    linhas_construcao(sl, circulos=[(fx + cel, H - 2 * cel, cel)], cor=BRANCO, alfa=0.85)
    mosaico(sl, d.get('mosaico', 'aprovado-canto'), fx, H - 2 * cel, cel)
    texto(sl, M, 0.55, fx - M - 0.45, 2.5, d['titulo'], fonte=INTER_L, tam=d.get('tam', 40),
          cor=VERDE_TITULO, entre=0.98, track=-0.03, forte=None, destaque=LIMA)
    y = 2.85
    if d.get('texto'):
        texto(sl, M, y, fx - M - 1.25, 1.2, d['texto'], fonte=INTER, tam=18, cor=LIMA, entre=1.15)
        y += 1.1
    if d.get('fecho'):
        texto(sl, M, y, fx - M - 1.25, 0.45, d['fecho'], fonte=INTER, tam=18, cor=LIMA, forte=None, entre=1.1)
    if d.get('qr'):
        logo_dominio(sl, 'logo-lima-navy', M, 4.85, 2.3)
        qr(sl, M, H - 1.5, 1.05, d['qr'], legenda='Aponte a câmera do\nseu celular e faça\nsua pesquisa.',
           legenda_esq=False)
    else:
        logo_dominio(sl, 'logo-lima-navy', M, H - 1.55, 2.3)
    ctx['sem_numero'] = True                     # o mosaico ocupa o canto do número


def L_moldura(sl, d, ctx):
    """Posts aprovados com moldura colorida: foto ao fundo, painel lima (ou laranja)
    com a foto recortada em cima e o título branco embaixo; logo em cartão branco."""
    foto(sl, d.get('foto_fundo', d['foto']), 0, 0, W, H, foco=tuple(d.get('foco_fundo', (0.6, 0.5))),
         base=ctx['base'])
    cor = MOLDURA.get(d.get('cor', 'lima'), d.get('cor', LIMA))
    px, py, pw, ph = 0.55, 0.45, 6.2, H - 0.9
    arredondado(sl, px, py, pw, ph, 0.25, cor=cor)
    foto(sl, d['foto'], px + 0.22, py + 0.22, pw - 0.44, 3.35, foco=tuple(d.get('foco', (0.5, 0.4))),
         base=ctx['base'], tl=0.16, tr=0.16, br=0.16, bl=0.16)
    texto(sl, px + 0.35, py + 3.8, pw - 0.6, 1.5, d['titulo'], fonte=INTER_L, tam=d.get('tam', 30),
          cor=BRANCO, entre=0.98, track=-0.03, forte=None, destaque=BRANCO)
    if d.get('texto'):
        texto(sl, px + 0.35, py + 5.25, pw - 0.6, 1.3, d['texto'], tam=14, cor=BRANCO, entre=1.25, forte=None)
    cw, ch = 4.3, 1.45
    cx, cy = W - cw - 0.45, H - ch - 0.75
    cartao = arredondado(sl, cx, cy, cw, ch, 0.2, cor=BRANCO)
    sombra(cartao, blur=0.3, dist=0.06, alfa=0.15)
    if d.get('qr'):
        logo_dominio(sl, 'logo-lima-navy', cx + 0.3, cy + 0.42, 2.0)
        qr(sl, cx + cw - 1.2, cy + 0.17, 1.1, d['qr'])
    else:
        logo_dominio(sl, 'logo-lima-navy', cx + 0.45, cy + 0.35, 2.7)
    ctx['cor_num'] = BRANCO


def L_hero(sl, d, ctx):
    """Topo dos e-mails aprovados: painel de cor com foto, chamada em caixa-alta leve e
    a frase gigante em Inter Tight ExtraBold minúscula."""
    fundo(sl, BRANCO)
    cor = MOLDURA.get(d.get('cor', 'laranja'), d.get('cor', LARANJA_A))
    arredondado(sl, 0.4, 0.4, W - 0.8, H - 0.8, 0.3, cor=cor)
    fx = 7.25
    foto(sl, d['foto'], fx, 0.7, W - fx - 0.7, H - 1.4, foco=tuple(d.get('foco', (0.5, 0.4))),
         base=ctx['base'], tl=0.2, tr=0.2, br=0.2, bl=0.2)
    if d.get('video'):
        play(sl, fx + (W - fx - 0.7) / 2 - 0.55, H / 2 - 0.55, 1.1)
    y = 1.2
    if d.get('chamada'):
        texto(sl, 1.0, y, fx - 1.4, 0.5, d['chamada'], fonte=INTER_L, tam=24, cor=BRANCO, maiusc=True)
        y += 0.55
    texto(sl, 0.95, y, fx - 1.2, 3.6, d['titulo'], fonte=INTER_XB, tam=d.get('tam', 88), cor=BRANCO,
          entre=0.82, track=-0.04)
    if d.get('apoio'):
        texto(sl, 1.0, H - 1.75, fx - 1.6, 0.9, d['apoio'], fonte=INTER_SB, tam=18, cor=BRANCO, entre=1.2,
              forte=None)
    ctx['cor_num'] = BRANCO


def L_passos_lista(sl, d, ctx):
    """Passos dos e-mails aprovados: número em círculo vazado, título forte, texto
    cinza e a pílula lima de ação; o celular com o site ao lado."""
    fundo(sl, BRANCO)
    tw = 7.0
    texto(sl, M, 0.55, tw, 1.5, d['titulo'], fonte=INTER_L, tam=28, cor=NAVY, entre=1.05, track=-0.02,
          forte=None, destaque=VERDE_TITULO)
    ps = d['passos']
    passo = min(1.45, 4.2 / len(ps))
    y = 2.2
    for i, p in enumerate(ps, start=1):
        numero_vazado(sl, M, y, i)
        t = p['titulo'] if '**' in p['titulo'] else f"**{p['titulo']}**"
        texto(sl, M + 0.8, y - 0.02, tw - 0.8, 0.5, t, fonte=INTER, tam=21, cor=NAVY,
              forte=None, entre=1.0, track=-0.03)
        texto(sl, M + 0.8, y + 0.47, tw - 0.8, passo - 0.5, p.get('texto', ''), tam=14, cor=CINZA, entre=1.2)
        y += passo
    if d.get('cta'):
        cta(sl, M, min(y + 0.1, H - 0.95), d['cta'])
    px = 8.3
    arredondado(sl, px, 0.55, W - px - M, H - 1.1, 0.3, cor=PAPEL)
    w = 2.35
    celular(sl, px + (W - px - M) / 2 - w / 2 - 0.55, 0.95, w, d.get('tela_mobile', 'site/home-mobile.png'))
    if d.get('tela_mobile_2'):
        celular(sl, px + (W - px - M) / 2 + 0.2, 1.9, w * 0.9, d['tela_mobile_2'])


def L_beneficios(sl, d, ctx):
    """Barras roxas de benefício com ícone em círculo (e-mail "Sem labirinto") e a
    frase-assinatura em verde com trechos fortes em lima."""
    fundo(sl, BRANCO)
    tw = 5.4
    if d.get('etiqueta'):
        etiqueta(sl, M, 0.9, d['etiqueta'])
    texto(sl, M, 1.55, tw, 3.6, d['titulo'], fonte=INTER_L, tam=d.get('tam', 32), cor=VERDE_TITULO,
          entre=1.05, track=-0.03, forte=None, destaque=LIMA)
    logo_dominio(sl, 'logo-lima-navy', M, H - 1.45, 2.2)
    bs = d['beneficios']
    bx, bw = 6.6, W - 6.6 - M
    bh = 0.95
    gap = 0.3
    y = (H - len(bs) * bh - (len(bs) - 1) * gap) / 2
    for b in bs:
        barra = arredondado(sl, bx + bh / 2, y, bw - bh / 2, bh, 0.22, cor=ROXO)
        cantos(barra, bw - bh / 2, bh, tl=0, bl=0, tr=0.22, br=0.22)
        circulo(sl, bx, y, bh, cor=BRANCO, borda=ROXO, esp=2.5)
        texto(sl, bx, y, bh, bh, b.get('icone', '+'), fonte=INTER_SB, tam=24, cor=ROXO, alinh='c', ancora='m')
        texto(sl, bx + bh + 0.3, y, bw - bh - 0.5, bh, b['texto'], fonte=INTER_M, tam=17, cor=BRANCO,
              ancora='m', entre=1.1)
        y += bh + gap


def L_assinatura(sl, d, ctx):
    """Rodapé dos e-mails aprovados como fecho: frase e logo em cima, faixa de mosaico
    roxo+laranja e o rodapé laranja com vídeo, QR e linha legal."""
    fundo(sl, BRANCO)
    cel = W / 6
    topo = H - 2 * cel + 0.55
    mosaico(sl, 'aprovado-faixa', 0, topo, cel)
    retangulo(sl, 0, topo + 2 * cel - 0.02, W, 1, LARANJA_A)
    texto(sl, M, 0.6, 8.2, 1.9, d['titulo'], fonte=INTER_L, tam=d.get('tam', 32), cor=VERDE_TITULO,
          entre=1.05, track=-0.03, forte=None, destaque=LIMA)
    logo_dominio(sl, 'logo-lima-navy', W - 3.3 - M, 0.75, 3.0)
    yb = topo + cel
    if d.get('video'):
        play(sl, 2.55, yb + 0.55, 0.85, d['video'])
    if d.get('qr'):
        qr(sl, W - 1.55 - M, yb + 0.3, 1.2, d['qr'], legenda='Aponte a câmera do\nseu celular e faça\nsua pesquisa.',
           cor_legenda=BRANCO)
    if d.get('legal'):
        texto(sl, M, H - 0.32, W - 2 * M, 0.25, d['legal'], tam=9, cor=BRANCO, alinh='c')
    ctx['cor_num'] = BRANCO
    ctx['sem_numero'] = True



# ---------------------------------------------------------------- tech (book comercial)

def grade_tech(sl, cor=BRANCO, alfa=0.05, nos=(), cor_no=LIMA):
    """Grade fina de 1 pol e pontos de cor: a pegada tech do fundo. Sobre branco,
    use cor='C9CCD3' e alfa≈0.4; sobre navy, branco a 5%."""
    for i in range(1, 14):
        linha(sl, i, 0, i, H, cor, 0.5, alfa=alfa)
    for j in range(1, 8):
        linha(sl, 0, j, W, j, cor, 0.5, alfa=alfa)
    for gx, gy in nos:
        circulo(sl, gx - 0.05, gy - 0.05, 0.1, cor=cor_no)


def _cabecalho(sl, d, x, y, w, escuro=False, tam=30):
    """Etiqueta + título + texto de apoio, empilhados. Devolve o y livre."""
    tc = BRANCO if escuro else NAVY
    if d.get('etiqueta'):
        etiqueta(sl, x, y, d['etiqueta'], cor=tc)
        y += 0.62
    linhas = sum(max(1, math.ceil(largura_texto(re.sub(r'[*=]', '', t), 'InterTight-Medium.ttf', tam) * 1.06 / w))
                 for t in d['titulo'].split('\n'))
    alt = linhas * tam / 72 * 1.08 + 0.1
    texto(sl, x, y, w, alt, d['titulo'], fonte=INTER_M, tam=tam, cor=tc, entre=1.02, track=-0.03,
          forte=INTER_SB, destaque=LIMA)
    y += alt + 0.15
    if d.get('texto'):
        texto(sl, x, y, w, 1.4, d['texto'], tam=d.get('tam_texto', 13.5), cor=tc, alfa=0.82 if escuro else None,
              entre=1.3, forte=INTER_SB)
        linhas_t = sum(max(1, math.ceil(largura_texto(re.sub(r'[*=]', '', t), 'InterTight-Regular.ttf',
                                                      d.get('tam_texto', 13.5)) * 1.08 / w))
                       for t in d['texto'].split('\n'))
        y += linhas_t * d.get('tam_texto', 13.5) / 72 * 1.3 + 0.25
    return y


def _tracejada(ln):
    ln.line.dash_style = MSO_LINE_DASH_STYLE.DASH
    return ln


def L_ecossistema(sl, d, ctx):
    """Hub e satélites. modo 'fragmentado': o paciente no centro, vias soltas e
    quebradas, sobre navy. modo 'conectado': o Guia no centro (celular com o site),
    vias ligadas em lima, sobre branco."""
    conectado = d.get('modo', 'conectado') == 'conectado'
    escuro = False
    fundo(sl, BRANCO if conectado else PAPEL)
    if not conectado:
        grade_tech(sl, cor='C9CCD3', alfa=0.4)
    tw = 4.3
    _cabecalho(sl, d, M, 0.75, tw, escuro=escuro, tam=d.get('tam', 30))
    cx, cy = 8.95, 4.0
    rx, ry = 3.25, 2.55
    nos = d['nos']
    n = len(nos)
    if conectado:
        for r in (1.55, 2.5):
            c = sl.shapes.add_shape(MSO_SHAPE.OVAL, I(cx - r * 1.25), I(cy - r), I(2 * r * 1.25), I(2 * r))
            c.fill.background()
            c.shadow.inherit = False
            _contorno(c, 'C9CCD3', 0.75, 0.9)
            _tracejada(c)
    pos = []
    for k in range(n):
        a = math.radians(-90 + 360 * k / n)
        pos.append((cx + rx * math.cos(a), cy + ry * math.sin(a)))
    for (nx, ny) in pos:
        if conectado:
            linha(sl, cx, cy, nx, ny, LIMA, 1.75)
        else:
            mx, my = cx + (nx - cx) * 0.42, cy + (ny - cy) * 0.42
            _tracejada(linha(sl, mx, my, nx, ny, 'B5B8C2', 1.25))
            circulo(sl, mx - 0.13, my - 0.13, 0.26, cor=LARANJA_A)
            texto(sl, mx - 0.13, my - 0.13, 0.26, 0.26, '×', fonte=INTER_SB, tam=11, cor=BRANCO,
                  alinh='c', ancora='m')
    if conectado:
        celular(sl, cx - 0.82, cy - 1.68, 1.64, d.get('tela_mobile', 'site/home-mobile.png'))
    else:
        circulo(sl, cx - 0.85, cy - 0.85, 1.7, cor=LARANJA_A)
        texto(sl, cx - 0.85, cy - 0.85, 1.7, 1.7, d.get('centro', 'Paciente\ncom a receita'), fonte=INTER_SB,
              tam=13, cor=BRANCO, alinh='c', ancora='m', entre=1.1)
    nw, nh = 2.45, 0.86
    for (nx, ny), no in zip(pos, nos):
        x = min(max(nx - nw / 2, 5.0), W - nw - 0.3)
        y = min(max(ny - nh / 2, 0.35), H - nh - 0.55)
        card = arredondado(sl, x, y, nw, nh, 0.16, cor=BRANCO,
                           borda=LIMA if conectado else 'D9D9D9', esp=1.25)
        sombra(card, blur=0.25, dist=0.06, alfa=0.12)
        tc = NAVY
        texto(sl, x + 0.18, y + 0.1, nw - 0.3, 0.32, no['titulo'], fonte=INTER_SB, tam=12, cor=tc, entre=1.0)
        texto(sl, x + 0.18, y + 0.4, nw - 0.3, 0.45, no.get('texto', ''), tam=9.5, cor=tc,
              entre=1.12)
    ctx['cor_num'] = NAVY


def L_arquitetura(sl, d, ctx):
    """Diagrama de camadas: fontes à esquerda, núcleo em camadas, públicos à direita.
    Para falar de IA, dados e governança sem foto e sem clichê. tom 'claro' (padrão)
    ou 'navy'."""
    escuro = d.get('tom', 'claro') == 'navy'
    fundo(sl, NAVY if escuro else BRANCO)
    if escuro:
        grade_tech(sl)
    else:
        grade_tech(sl, cor='C9CCD3', alfa=0.4)
    tc = BRANCO if escuro else NAVY
    ac = LIMA if escuro else LARANJA_A
    rot = LIMA if escuro else VERDE_TITULO
    _cabecalho(sl, d, M, 0.5, 8.8, escuro=escuro, tam=d.get('tam', 28))
    y0, y1 = 2.75, H - 0.65
    ent, cam, sai = d['entradas'], d['camadas'], d['saidas']
    lx, lw = M, 2.55
    texto(sl, lx, y0 - 0.38, lw, 0.3, d.get('rotulo_entradas', 'FONTES'), fonte=INTER_SB, tam=9.5, cor=rot,
          track=0.12)
    hch = 0.46
    passo = (y1 - y0 - hch) / max(1, len(ent) - 1)
    bus_x = lx + lw + 0.32
    fio = '8A8FA8' if escuro else 'B5B8C2'
    ys = []
    for i, e in enumerate(ent):
        y = y0 + i * passo
        arredondado(sl, lx, y, lw, hch, hch / 2, cor='22274A' if escuro else PAPEL,
                    borda='3A3F63' if escuro else 'D9D9D9', esp=0.75)
        texto(sl, lx + 0.2, y, lw - 0.3, hch, e, tam=10.5, cor=tc, ancora='m', quebra=False)
        linha(sl, lx + lw, y + hch / 2, bus_x, y + hch / 2, fio, 0.75)
        ys.append(y + hch / 2)
    linha(sl, bus_x, ys[0], bus_x, ys[-1], fio, 0.75)
    cx, cw = bus_x + 0.55, 5.05
    seta(sl, bus_x, (y0 + y1) / 2, cx - 0.05, (y0 + y1) / 2, ac, 1.5)
    texto(sl, cx, y0 - 0.38, cw, 0.3, d.get('rotulo_nucleo', 'NÚCLEO GUIA DO PACIENTE'), fonte=INTER_SB, tam=9.5,
          cor=rot, track=0.12)
    gap = 0.12
    ch = (y1 - y0 - gap * (len(cam) - 1)) / len(cam)
    for i, c in enumerate(cam):
        y = y0 + i * (ch + gap)
        caixa = arredondado(sl, cx, y, cw, ch, 0.14, cor='1F2444' if escuro else BRANCO,
                            borda='3A3F63' if escuro else 'D9D9D9', esp=0.75)
        if not escuro:
            sombra(caixa, blur=0.2, dist=0.03, alfa=0.08)
        retangulo(sl, cx, y + 0.14, 0.07, ch - 0.28, ac)
        texto(sl, cx + 0.3, y, 0.8, ch, f'{i + 1:02d}', fonte=QUARK, tam=20, cor=ac, ancora='m')
        texto(sl, cx + 1.05, y + 0.12, cw - 1.25, 0.32, c['titulo'], fonte=INTER_SB, tam=13.5, cor=tc)
        texto(sl, cx + 1.05, y + 0.44, cw - 1.25, ch - 0.5, c.get('texto', ''), tam=10.5, cor=tc,
              alfa=0.78 if escuro else None, entre=1.15)
    rx = cx + cw + 0.85
    rw = W - rx - M
    seta(sl, cx + cw + 0.05, (y0 + y1) / 2, rx - 0.08, (y0 + y1) / 2, ac, 1.5)
    texto(sl, rx, y0 - 0.38, rw, 0.3, d.get('rotulo_saidas', 'PARA QUEM'), fonte=INTER_SB, tam=9.5, cor=rot,
          track=0.12)
    sh_ = 0.85
    gy = (y1 - y0 - sh_ * len(sai)) / max(1, len(sai) - 1) if len(sai) > 1 else 0
    for i, sa in enumerate(sai):
        y = y0 + i * (sh_ + gy) if len(sai) > 1 else (y0 + y1 - sh_) / 2
        arredondado(sl, rx, y, rw, sh_, 0.16, cor=BRANCO if escuro else LARANJA_A)
        texto(sl, rx + 0.2, y, rw - 0.3, sh_, sa, fonte=INTER_SB, tam=12.5, cor=NAVY if escuro else BRANCO,
              ancora='m', entre=1.05)
    ctx['cor_num'] = tc


def L_blocos(sl, d, ctx):
    """2 a 4 blocos numerados lado a lado, sobre papel: problemas, pilares, premissas."""
    fundo(sl, PAPEL)
    y = _cabecalho(sl, d, M, 0.55, W - 2 * M - 1.0, tam=d.get('tam', 30))
    bs = d['blocos']
    n = len(bs)
    gap = 0.25
    cw = (W - 2 * M - gap * (n - 1)) / n
    y = max(y + 0.1, 2.9)
    ch = H - 0.75 - y
    alvo = d.get('destaque')
    for i, b in enumerate(bs):
        x = M + i * (cw + gap)
        on = i == alvo
        card = arredondado(sl, x, y, cw, ch, 0.24, cor=LARANJA_A if on else BRANCO)
        sombra(card, blur=0.25, dist=0.04, alfa=0.08)
        tc = BRANCO if on else NAVY
        texto(sl, x + 0.3, y + 0.28, 1.0, 0.5, b.get('indice', f'{i + 1:02d}'), fonte=QUARK, tam=22,
              cor=BRANCO if on else VERDE_TITULO)
        if b.get('tag'):
            texto(sl, x + cw - 2.0, y + 0.36, 1.7, 0.3, b['tag'], fonte=INTER_SB, tam=8.5, cor=tc, alinh='r',
                  maiusc=True, track=0.1, alfa=0.7)
        linha(sl, x + 0.3, y + 0.92, x + cw - 0.3, y + 0.92, BRANCO if on else 'D9D9D9', 1)
        texto(sl, x + 0.3, y + 1.12, cw - 0.6, 0.75, b['titulo'], fonte=INTER_SB, tam=16, cor=tc, entre=1.05)
        texto(sl, x + 0.3, y + 1.85, cw - 0.6, ch - 2.0, b.get('texto', ''), tam=12, cor=tc,
              alfa=0.95 if on else None, entre=1.3)


def L_duas_colunas(sl, d, ctx):
    """Duas listas lado a lado (papel x laranja) com checks: valor por público."""
    fundo(sl, BRANCO)
    y = _cabecalho(sl, d, M, 0.55, W - 2 * M, tam=d.get('tam', 28))
    y = max(y + 0.1, 2.35)
    cols = d['colunas']
    gap = 0.35
    cw = (W - 2 * M - gap) / 2
    ch = H - 0.75 - y
    for i, c in enumerate(cols[:2]):
        x = M + i * (cw + gap)
        escuro = i == 1
        arredondado(sl, x, y, cw, ch, 0.26, cor=LARANJA_A if escuro else PAPEL)
        tc = BRANCO if escuro else NAVY
        if c.get('tag'):
            etiqueta(sl, x + 0.4, y + 0.38, c['tag'], cor=tc)
        texto(sl, x + 0.4, y + 0.95, cw - 0.8, 0.5, c['titulo'], fonte=INTER_SB, tam=19, cor=tc, track=-0.02)
        iy = y + 1.65
        passo = min(0.78, (ch - 1.85) / max(1, len(c['itens'])))
        for it in c['itens']:
            circulo(sl, x + 0.4, iy + 0.02, 0.3, cor=BRANCO if escuro else LIMA)
            texto(sl, x + 0.4, iy + 0.02, 0.3, 0.3, '✓', fonte=INTER_SB, tam=10, cor=LARANJA_A if escuro else NAVY,
                  alinh='c', ancora='m')
            texto(sl, x + 0.9, iy - 0.02, cw - 1.3, passo, it, tam=13.5, cor=tc, entre=1.2, forte=INTER_SB)
            iy += passo
    ctx['cor_num'] = NAVY


def _wireframe(sl, x, y, w, h):
    """Esquema de interface desenhado (formulário com etapas), para produto sem tela
    pronta. É ilustração: não se apresenta como print."""
    arredondado(sl, x, y, w, h, 0.12, cor=BRANCO)
    retangulo(sl, x, y + 0.02, w, 0.28, VERDE_TITULO)
    cantos(sl.shapes[-1], w, 0.28, tl=0.12, tr=0.12)
    yy = y + 0.45
    for k, frac in enumerate((0.8, 0.55, 0.7)):
        circulo(sl, x + 0.15, yy, 0.16, cor=LIMA if k < 2 else 'D9D9D9')
        arredondado(sl, x + 0.42, yy + 0.03, (w - 0.6) * frac, 0.1, 0.05, cor='D9D9D9')
        yy += 0.3
    arredondado(sl, x + w - 1.05, y + h - 0.38, 0.85, 0.24, 0.12, cor=LIMA)


def L_solucoes(sl, d, ctx):
    """Portfólio em colunas de cor: público, visual do produto, nome e entregas."""
    fundo(sl, BRANCO)
    _cabecalho(sl, d, M, 0.45, 8.6, tam=d.get('tam', 30))
    so = d['solucoes']
    n = len(so)
    cores = d.get('cores', [LARANJA_A, '2F62AC', '1A8D56'])
    gap = 0.22
    cw = (W - 2 * M - gap * (n - 1)) / n
    y = 2.2
    ch = H - 0.6 - y
    for i, s_ in enumerate(so):
        x = M + i * (cw + gap)
        arredondado(sl, x, y, cw, ch, 0.26, cor=cores[i % len(cores)])
        etiqueta(sl, x + 0.3, y + 0.28, s_.get('publico', ''), cor=BRANCO)
        vy, vh = y + 0.82, 1.4
        if s_.get('tela'):
            nb_w = min(2.05, cw - 0.8)
            notebook(sl, x + (cw - nb_w) / 2, vy, nb_w, s_['tela'])
        elif s_.get('mascote'):
            dd = 1.3
            circulo(sl, x + (cw - dd) / 2, vy, dd, cor=BRANCO, borda=LIMA, esp=2)
            m = 0.17
            sl.shapes.add_picture(asset(s_['mascote'], ctx['base']), I(x + (cw - dd) / 2 + m), I(vy + m),
                                  I(dd - 2 * m), I(dd - 2 * m))
        else:
            _wireframe(sl, x + (cw - 2.2) / 2, vy, 2.2, 1.35)
        ty = vy + vh + 0.18
        texto(sl, x + 0.3, ty, cw - 0.6, 0.65, s_['nome'], fonte=INTER_SB, tam=15, cor=BRANCO, entre=1.05)
        nl = max(1, math.ceil(largura_texto(s_['nome'], 'InterTight-SemiBold.ttf', 15) * 1.1 / (cw - 0.6)))
        iy = ty + nl * 0.27 + 0.2
        for it in s_.get('itens', []):
            circulo(sl, x + 0.3, iy + 0.07, 0.08, cor=LIMA)
            texto(sl, x + 0.5, iy, cw - 0.8, 0.5, it, tam=10.5, cor=BRANCO, entre=1.15)
            nl = max(1, math.ceil(largura_texto(it, 'InterTight-Regular.ttf', 10.5) * 1.12 / (cw - 0.8)))
            iy += nl * 0.19 + 0.13
        if s_.get('rodape'):
            texto(sl, x + 0.3, max(iy + 0.05, y + ch - 0.55), cw - 0.6, 0.45, s_['rodape'], tam=8.5, cor=BRANCO,
                  alfa=0.75, entre=1.15)


def L_telas(sl, d, ctx):
    """Fluxo em telas de celular: texto à esquerda, telas em escada com seta lima."""
    fundo(sl, PAPEL)
    tw = 4.1
    y = _cabecalho(sl, d, M, 0.9, tw, tam=d.get('tam', 30))
    for it in d.get('itens', []):
        circulo(sl, M, y + 0.08, 0.13, cor=LIMA)
        texto(sl, M + 0.3, y, tw - 0.3, 0.5, it, tam=13, entre=1.2, forte=INTER_SB)
        y += 0.5
    ts = d['telas']
    n = len(ts)
    w = 1.78
    x0 = 5.0
    gap = (W - 0.45 - x0 - n * w) / max(1, n - 1)
    for i, t in enumerate(ts):
        x = x0 + i * (w + gap)
        yy = 0.7 if i % 2 == 0 else 1.25
        celular(sl, x, yy, w, t['tela'])
        if i < n - 1:
            seta(sl, x + w + 0.04, yy + 1.9 + (0.28 if i % 2 == 0 else -0.28), x + w + gap - 0.04,
                 yy + 1.9 + (0.28 if i % 2 == 0 else -0.28), LIMA, 1.5)
        texto(sl, x, yy + w * 2.05 + 0.15, w, 0.3, f'PASSO {i + 1} DE {n}', fonte=INTER_SB, tam=8.5,
              cor=VERDE_TITULO, alinh='c', track=0.1)
        texto(sl, x - 0.1, yy + w * 2.05 + 0.42, w + 0.2, 0.5, t.get('rotulo', ''), fonte=INTER_M, tam=11.5,
              alinh='c', entre=1.1)


def L_diferenciais(sl, d, ctx):
    """Texto e citação à esquerda, painel navy de números à direita."""
    fundo(sl, BRANCO)
    tw = 6.2
    y = _cabecalho(sl, d, M, 0.7, tw, tam=d.get('tam', 30))
    if d.get('citacao'):
        y = max(y, 3.9)
        q = arredondado(sl, M, y, tw, 1.75, 0.2, cor=PAPEL)
        texto(sl, M + 0.25, y + 0.05, 0.8, 0.9, '“', fonte=PLAYFAIR_SB, tam=60, cor=LIMA)
        texto(sl, M + 0.95, y + 0.25, tw - 1.2, 1.4, d['citacao'], fonte=PLAYFAIR, tam=13.5, entre=1.3,
              forte=PLAYFAIR_SB)
    px = M + tw + 0.55
    cor_p = PAINEL.get(d.get('painel', 'laranja'), d.get('painel', LARANJA_A))
    painel = retangulo(sl, px, 0, W - px, H, cor_p)
    cantos(painel, W - px, H, tl=0.6)
    ns = d['numeros']
    passo = (H - 1.5) / len(ns)
    for i, v in enumerate(ns):
        yy = 0.75 + i * passo
        texto(sl, px + 0.55, yy, 2.4, passo - 0.2, v['valor'], fonte=QUARK, tam=d.get('tam_valor', 34),
              cor=LIMA if cor_p == NAVY else BRANCO, ancora='m', quebra=False)
        texto(sl, px + 2.95, yy, W - px - 3.4, passo - 0.2, v['rotulo'], tam=12.5, cor=BRANCO, ancora='m',
              entre=1.2)
        if i < len(ns) - 1:
            linha(sl, px + 0.55, yy + passo - 0.1, W - 0.6, yy + passo - 0.1, BRANCO, 0.5, alfa=0.35)
    if d.get('fonte'):
        texto(sl, M, H - 0.75, tw, 0.3, 'Fonte: ' + d['fonte'], tam=9, cor=CINZA)
    ctx['cor_rodape'] = NAVY
    ctx['cor_num'] = BRANCO



def _parede(sl, x1, y1, x2, y2, cor=NAVY, esp=6.5):
    ln = linha(sl, x1, y1, x2, y2, cor, esp)
    ln.line._get_or_add_ln().set('cap', 'rnd')
    return ln


def _beco(sl, x, y, d=0.3):
    circulo(sl, x - d / 2, y - d / 2, d, cor=LARANJA_A)
    texto(sl, x - d / 2, y - d / 2, d, d, '×', fonte=INTER_SB, tam=d * 40, cor=BRANCO, alinh='c', ancora='m')


def _glifo(sl, x, y, s_, c1, c2, canto):
    """Marcador de lista feito de uma célula de mosaico: quadrado e quarto de círculo."""
    retangulo(sl, x, y, s_, s_, c1)
    ox, oy = {'tl': (x, y), 'tr': (x + s_, y), 'bl': (x, y + s_), 'br': (x + s_, y + s_)}[canto]
    a0 = {'tl': 0, 'tr': 90, 'br': 180, 'bl': 270}[canto]
    pts = [(ox, oy)] + [(ox + s_ * math.cos(math.radians(a0 + 90 * i / 24)),
                         oy + s_ * math.sin(math.radians(a0 + 90 * i / 24))) for i in range(25)]
    poligono(sl, pts, c2)


def L_labirinto(sl, d, ctx):
    """A dor como labirinto (ideia da fundadora, redesenhada no KV): o paciente no
    centro, as vias de acesso nos cantos, cada caminho tracejado termina num beco (×).
    À esquerda, as dores em lista com marcadores de mosaico."""
    fundo(sl, BRANCO)
    tw = 4.75
    y = _cabecalho(sl, d, M, 0.5, tw, tam=d.get('tam', 30)) - 0.1
    pares = [('E55811', '5B296E', 'br'), ('1A8D56', 'C4CC03', 'bl'), ('2F62AC', 'EE8021', 'tr'),
             ('5B296E', 'E55811', 'tl')]
    dores = d.get('dores', [])
    y += 0.05
    for i, dr in enumerate(dores):
        c1, c2, ca = pares[i % len(pares)]
        _glifo(sl, M, y + 0.04, 0.4, c1, c2, ca)
        texto(sl, M + 0.6, y, tw - 0.6, 0.3, dr['titulo'], fonte=INTER_SB, tam=14, entre=1.0)
        nl = max(1, math.ceil(largura_texto(dr.get('texto', ''), 'InterTight-Regular.ttf', 10.5) * 0.98 / (tw - 0.6)))
        texto(sl, M + 0.6, y + 0.3, tw - 0.6, nl * 0.19, dr.get('texto', ''), tam=10.5, entre=1.15)
        y += 0.32 + nl * 0.18 + 0.14
    if d.get('gargalo'):
        g = d['gargalo']
        gy = H - 1.6
        arredondado(sl, M, gy, tw, 1.0, 0.18, cor=PAPEL)
        texto(sl, M + 0.25, gy + 0.12, tw - 0.5, 0.45, '“' + g['fala'] + '”', fonte=PLAYFAIR, tam=15, entre=1.05)
        texto(sl, M + 0.25, gy + 0.55, tw - 0.5, 0.4, g.get('legenda', ''), tam=10, cor=CINZA, entre=1.15,
              forte=INTER_SB)

    # labirinto
    cx, cy, R = 9.75, 3.75, 2.0
    arredondado(sl, cx - R - 0.4, cy - R - 0.4, 2 * R + 0.8, 2 * R + 0.8, 0.45, cor=PAPEL)
    aneis = [R, R * 0.665, R * 0.33]

    def rot(px, py, k):
        for _ in range(k):
            px, py = -py, px
        return cx + px, cy + py

    def seg_lado(h, a, b, k):
        """Trecho da parede de cima de um anel de meia-largura h, de x=a a x=b, girado k*90°."""
        x1, y1 = rot(a, -h, k)
        x2, y2 = rot(b, -h, k)
        _parede(sl, x1, y1, x2, y2)

    def parede_local(ax, ay, bx, by, k):
        x1, y1 = rot(ax, ay, k)
        x2, y2 = rot(bx, by, k)
        _parede(sl, x1, y1, x2, y2)

    h0, h1, h2 = aneis
    for k in range(4):
        # anel externo: porta perto da esquerda de cada lado (catavento)
        seg_lado(h0, -h0, -1.65, k)
        seg_lado(h0, -1.15, h0, k)
        # anel do meio: porta perto da direita
        seg_lado(h1, -h1, 0.45, k)
        seg_lado(h1, 0.9, h1, k)
        # paredes que fecham os corredores: os becos
        parede_local(-0.2, -h0, -0.2, -h1, k)
        parede_local(0.95, -h1, 0.95, -h2, k)
    # anel interno: uma porta só, embaixo
    for k in range(4):
        if k == 2:
            seg_lado(h2, -h2, -0.2, k)
            seg_lado(h2, 0.2, h2, k)
        else:
            seg_lado(h2, -h2, h2, k)
    # paciente no centro
    pc = 0.66
    circulo(sl, cx - pc / 2, cy - pc / 2 - 0.12, pc, cor=LARANJA_A)
    circulo(sl, cx - 0.09, cy - 0.37, 0.18, cor=BRANCO)
    corpo = retangulo(sl, cx - 0.17, cy - 0.17, 0.34, 0.2, BRANCO)
    cantos(corpo, 0.34, 0.2, tl=0.1, tr=0.1)
    texto(sl, cx - 0.6, cy + 0.27, 1.2, 0.25, d.get('centro', 'O paciente'), fonte=INTER_SB, tam=9.5,
          alinh='c', ancora='m')

    # vias nos cantos, com o caminho que acaba no beco
    vias = d['vias'][:4]
    cw_, chh = 2.4, 0.92
    cantos_xy = [(6.0, 0.35), (W - 0.3 - cw_, 0.35), (W - 0.3 - cw_, 6.25 - chh + 0.25), (6.0, 6.25 - chh + 0.25)]
    for k, via in enumerate(vias):
        kx, ky = cantos_xy[k]
        pts = [rot(-1.4, -h0 - 0.55, k), rot(-1.4, -(h0 + h1) / 2, k), rot(-0.42, -(h0 + h1) / 2, k)]
        ccx, ccy = kx + cw_ / 2, ky + chh / 2
        _tracejada(linha(sl, ccx, ccy, pts[0][0], pts[0][1], '8A8FA8', 1.4))
        for a, b in zip(pts, pts[1:]):
            _tracejada(linha(sl, a[0], a[1], b[0], b[1], '8A8FA8', 1.4))
        _beco(sl, *pts[-1])
    for k, via in enumerate(vias):
        kx, ky = cantos_xy[k]
        card = arredondado(sl, kx, ky, cw_, chh, 0.16, cor=BRANCO, borda='E3E3E3', esp=0.75)
        sombra(card, blur=0.25, dist=0.05, alfa=0.12)
        retangulo(sl, kx + 0.18, ky + 0.2, 0.06, chh - 0.4, LARANJA_A)
        texto(sl, kx + 0.36, ky + 0.12, cw_ - 0.5, 0.3, via['titulo'], fonte=INTER_SB, tam=12, entre=1.0)
        texto(sl, kx + 0.36, ky + 0.42, cw_ - 0.5, 0.48, via.get('texto', ''), tam=9.5, entre=1.12)
    ctx['cor_num'] = NAVY



LAYOUTS = {k[2:]: v for k, v in globals().items() if k.startswith('L_')}


def gerar(env, saida, base=None):
    _BASE[0] = base
    prs = Presentation()
    prs.slide_width, prs.slide_height = I(W), I(H)
    vazio = prs.slide_layouts[6]
    for i, d in enumerate(env['slides'], start=1):
        sl = prs.slides.add_slide(vazio)
        ctx = {'base': base, 'cor_num': NAVY}
        lay = d['layout']
        if lay not in LAYOUTS:
            raise SystemExit(f'layout desconhecido: {lay}. Use um de: {", ".join(sorted(LAYOUTS))}')
        LAYOUTS[lay](sl, d, ctx)
        if lay not in ('capa',) and d.get('numerar', True) and not ctx.get('sem_numero'):
            numero_pagina(sl, i, ctx['cor_num'])
        if env.get('rodape') and lay not in ('capa', 'fecho', 'assinatura', 'secao', 'vidro', 'hero', 'moldura'):
            texto(sl, M, H - 0.42, 8.5, 0.25, env['rodape'], tam=8, cor=ctx.get('cor_rodape', ctx['cor_num']),
                  alfa=0.6)
        if d.get('notas'):
            sl.notes_slide.notes_text_frame.text = d['notas']
    prs.core_properties.title = env.get('titulo', 'Guia do Paciente')
    prs.core_properties.author = env.get('autor', 'Guia do Paciente')
    prs.save(saida)
    return saida


if __name__ == '__main__':
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    caminho = sys.argv[1]
    env = json.load(open(caminho, encoding='utf-8'))
    saida = sys.argv[2] if len(sys.argv) > 2 else env.get('saida', 'deck-guia-do-paciente.pptx')
    print(gerar(env, saida, base=os.path.dirname(os.path.abspath(caminho))))
