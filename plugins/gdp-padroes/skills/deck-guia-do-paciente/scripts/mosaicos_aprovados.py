"""Constrói os mosaicos das peças aprovadas (campanha "Tem receita na mão", out/2026)
no mesmo formato dos mosaicos extraídos do brand book.

    python mosaicos_aprovados.py

As peças chegaram em bitmap, então não há vetor para extrair: cada célula foi lida das
artes e é descrita abaixo com as mesmas primitivas que elas usam (quarto de círculo,
quadrado, arco em faixas, anel, quarto de círculo listrado). Coordenadas em células;
(0, 0) é o canto superior esquerdo da composição. Não mude a especificação sem uma
peça aprovada que mostre a mudança.

- aprovado-canto: post "médico entrega a receita" (1080x1080), canto inferior direito,
  4 x 2 células, sobre a foto (células sem fundo deixam a foto aparecer).
- aprovado-faixa: e-mails "Como usar o Guia" e "Sem labirinto", faixa do rodapé,
  6 x 2 células; a segunda linha é o começo do rodapé laranja.
"""
import json
import math
import os

SAIDA = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'mosaicos'))
U = 121.6            # pt por célula, igual aos mosaicos do brand book
K = 0.5522847498     # constante do arco de Bézier para um quarto de círculo

ROXO, LAR, LAR2, CINZA, BRANCO = '5B296E', 'E55811', 'EE8021', 'EEF0F2', 'FFFFFF'

# canto -> ângulo inicial do quarto de círculo (sentido horário, y para baixo)
_INICIO = {'tl': 0, 'tr': 90, 'br': 180, 'bl': 270}


def _q(cx, cy, r, canto):
    """Quarto de disco com centro em (cx, cy), voltado para dentro da célula cujo canto
    `canto` é esse centro. Ex.: canto 'br' = centro no canto inferior direito da célula."""
    a0 = math.radians(_INICIO[canto])
    a1 = a0 + math.pi / 2
    p0 = (cx + r * math.cos(a0), cy + r * math.sin(a0))
    p1 = (cx + r * math.cos(a1), cy + r * math.sin(a1))
    c1 = (p0[0] - K * r * math.sin(a0), p0[1] + K * r * math.cos(a0))
    c2 = (p1[0] + K * r * math.sin(a1), p1[1] - K * r * math.cos(a1))
    return [['M', cx, cy], ['L', *p0], ['C', *c1, *c2, *p1], ['Z']]


def _quadrado(x, y, w=1, h=1):
    return [['M', x, y], ['L', x + w, y], ['L', x + w, y + h], ['L', x, y + h], ['Z']]


def _disco(cx, cy, r):
    ops = [['M', cx + r, cy]]
    for i in range(4):
        a0, a1 = i * math.pi / 2, (i + 1) * math.pi / 2
        p0 = (cx + r * math.cos(a0), cy + r * math.sin(a0))
        p1 = (cx + r * math.cos(a1), cy + r * math.sin(a1))
        c1 = (p0[0] - K * r * math.sin(a0), p0[1] + K * r * math.cos(a0))
        c2 = (p1[0] + K * r * math.sin(a1), p1[1] - K * r * math.cos(a1))
        ops.append(['C', *c1, *c2, *p1])
    ops.append(['Z'])
    return ops


def _listras_br(cx, cy, n=15, cheio=0.5):
    """Quarto de disco centrado no canto inferior direito, preenchido por listras
    horizontais (post da receita). Cada listra é a faixa recortada pelo arco."""
    formas = []
    passo = 1.0 / n
    for i in range(n):
        y0 = cy - 1 + i * passo + passo * (1 - cheio) / 2
        y1 = y0 + passo * cheio
        pts = []
        for j in range(9):
            y = y0 + (y1 - y0) * j / 8
            pts.append((cx - math.sqrt(max(0.0, 1 - (cy - y) ** 2)), y))
        ops = [['M', cx, y0]] + [['L', *p] for p in pts] + [['L', cx, y1], ['Z']]
        formas.append(ops)
    return formas


def _arco_bl(cx, cy, fundo):
    """Arco em faixas centrado no canto inferior esquerdo: claro, escuro, miolo."""
    return [(LAR2, _q(cx, cy, 1.0, 'bl')), (LAR, _q(cx, cy, 0.73, 'bl')), (fundo, _q(cx, cy, 0.5, 'bl'))]


def _anel(x, y):
    """Anel branco num quadrado laranja-claro, miolo laranja-claro."""
    return [(LAR2, _quadrado(x, y)), (BRANCO, _disco(x + 0.5, y + 0.5, 0.476)),
            (LAR2, _disco(x + 0.5, y + 0.5, 0.266))]


def canto():
    f = []
    # linha 1: semicírculo roxo/laranja, listras, quarto roxo pendurado
    f.append((ROXO, _q(1, 1, 1, 'br')))
    f.append((LAR, _q(1, 1, 1, 'bl')))
    f += [(ROXO, s) for s in _listras_br(3, 1)]
    f.append((ROXO, _q(4, 0, 1, 'tr')))
    # linha 2: quarto laranja, arco sobre roxo, quarto laranja-claro, anel
    f.append((LAR, _q(1, 1, 1, 'tr')))
    f.append((ROXO, _quadrado(1, 1)))
    f += _arco_bl(1, 2, ROXO)
    f.append((LAR2, _q(2, 1, 1, 'tl')))
    f += _anel(3, 1)
    return 4, 2, f


def faixa():
    f = []
    for c in (0, 1, 3, 5):
        f.append((CINZA, _quadrado(c, 0)))
    f.append((LAR, _q(0, 1, 1, 'bl')))
    f.append((LAR, _q(2, 0, 1, 'tr')))
    f.append((ROXO, _quadrado(2, 0)))
    f += _arco_bl(2, 1, ROXO)
    f.append((ROXO, _q(3, 1, 1, 'bl')))
    f += _anel(4, 0)
    f.append((ROXO, _q(6, 1, 1, 'br')))
    # linha 2: começo do rodapé laranja, com o quarto branco à esquerda
    f.append((LAR, _quadrado(0, 1, 6, 1)))
    f.append((BRANCO, _q(0, 1, 1, 'tl')))
    return 6, 2, f


def gravar(nome, colunas, linhas, formas):
    def esc(ops):
        return [[o[0]] + [round(v * U, 3) for v in o[1:]] for o in ops]
    comp = {'nome': nome, 'origem': 'peças aprovadas, out/2026', 'celula': U, 'colunas': colunas,
            'linhas': linhas, 'largura': colunas * U, 'altura': linhas * U,
            'formas': [{'cor': c, 'd': esc(ops)} for c, ops in formas]}
    json.dump(comp, open(os.path.join(SAIDA, nome + '.json'), 'w'), separators=(',', ':'))
    paths = []
    for f in comp['formas']:
        d = ' '.join(o[0] + ' '.join(str(v) for v in o[1:]) for o in f['d'])
        paths.append(f'<path d="{d}" fill="#{f["cor"]}"/>')
    open(os.path.join(SAIDA, nome + '.svg'), 'w').write(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {comp["largura"]} {comp["altura"]}" '
        f'width="{comp["largura"]}" height="{comp["altura"]}">{"".join(paths)}</svg>')
    print(nome, len(formas))


if __name__ == '__main__':
    gravar('aprovado-canto', *canto())
    gravar('aprovado-faixa', *faixa())
