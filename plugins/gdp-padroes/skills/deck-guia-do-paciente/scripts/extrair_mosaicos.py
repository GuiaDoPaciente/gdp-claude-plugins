"""Extrai os mosaicos do brand book para assets/mosaicos/, sem redesenhar nada.

    python extrair_mosaicos.py "Brand Guideline - Guia do Paciente.pdf"

Os mosaicos não são gerados: são os caminhos vetoriais do próprio PDF, na ordem de
empilhamento original, com as cores originais. Cada composição vira um JSON (lido pelo
gerar_deck.py) e um SVG (para conferir a olho contra o PDF).

Duas composições, em seis versões de cor, todas do brand book de abril/2026:
- capa: pág. 1 (multicor) e pág. 20 (navy), 7 x 3 células
- cores: págs. 8 (verde), 10 (quente), 12 (azul) e 14 (multicor), 7 x 3 células, das
  quais o brand book mostra 2,5 (a faixa de baixo cobre o resto)

Precisa de pymupdf (`pip install pymupdf`), só para extrair. O gerador não precisa.
"""
import json
import os
import sys

import fitz

SAIDA = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'mosaicos'))

# nome, página, topo da composição (pt), célula (pt)
COMPOSICOES = [
    ('capa-multicor', 1, 232.0),
    ('capa-navy', 20, -2.0),
    ('cores-verde', 8, -3.5),
    ('cores-quente', 10, -3.5),
    ('cores-azul', 12, -3.5),
    ('cores-multicor', 14, -3.5),
]


def hx(c):
    return '%02X%02X%02X' % tuple(round(v * 255) for v in c[:3])


def caminho(dr, ox, oy):
    ops, cur = [], None

    def mv(p):
        nonlocal cur
        if cur is None or abs(cur.x - p.x) > 1e-3 or abs(cur.y - p.y) > 1e-3:
            ops.append(['M', round(p.x - ox, 3), round(p.y - oy, 3)])

    for it in dr['items']:
        if it[0] == 'l':
            mv(it[1])
            ops.append(['L', round(it[2].x - ox, 3), round(it[2].y - oy, 3)])
            cur = it[2]
        elif it[0] == 'c':
            mv(it[1])
            ops.append(['C'] + [round(v, 3) for q in it[2:5] for v in (q.x - ox, q.y - oy)])
            cur = it[4]
        elif it[0] == 're':
            r = it[1]
            ops += [['M', r.x0 - ox, r.y0 - oy], ['L', r.x1 - ox, r.y0 - oy], ['L', r.x1 - ox, r.y1 - oy],
                    ['L', r.x0 - ox, r.y1 - oy], ['Z']]
            cur = None
        elif it[0] == 'qu':
            q = it[1]
            ops += [['M', q.ul.x - ox, q.ul.y - oy], ['L', q.ur.x - ox, q.ur.y - oy],
                    ['L', q.lr.x - ox, q.lr.y - oy], ['L', q.ll.x - ox, q.ll.y - oy], ['Z']]
            cur = None
    if ops and ops[-1] != ['Z']:
        ops.append(['Z'])
    return ops


def extrair(pdf):
    doc = fitz.open(pdf)
    os.makedirs(SAIDA, exist_ok=True)
    for nome, pag, topo in COMPOSICOES:
        p = doc[pag - 1]
        formas = []
        for dr in p.get_drawings():
            r = dr['rect']
            if not dr.get('fill') or dr['type'] not in ('f', 'fs'):
                continue
            if r.width > 300 or r.height > 300:      # fundo de página e faixa de texto
                continue
            if max(r.width, r.height) < 55:            # logo, numeração, fios
                continue
            if r.y0 < topo - 10 or r.y0 > topo + 3 * 122:
                continue
            formas.append({'cor': hx(dr['fill']), 'd': caminho(dr, 0.0, topo)})
        comp = {'nome': nome, 'pagina': pag, 'celula': 121.6, 'colunas': 7, 'linhas': 3,
                'largura': 842.0, 'altura': 3 * 121.6, 'formas': formas}
        json.dump(comp, open(os.path.join(SAIDA, nome + '.json'), 'w'), separators=(',', ':'))
        paths = []
        for f in formas:
            d = ' '.join(o[0] + ' '.join(str(v) for v in o[1:]) for o in f['d'])
            paths.append(f'<path d="{d}" fill="#{f["cor"]}"/>')
        open(os.path.join(SAIDA, nome + '.svg'), 'w').write(
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 842 {3 * 121.6}" '
            f'width="842" height="{3 * 121.6}">{"".join(paths)}</svg>')
        print(nome, len(formas))


if __name__ == '__main__':
    extrair(sys.argv[1])
