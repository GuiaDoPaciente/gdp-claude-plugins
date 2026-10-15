"""Aplica um print do site do Guia do Paciente sobre a tela de um aparelho numa foto.

Regra do KV: quando aparece tela de celular ou computador numa foto do deck, a tela
mostra o site do Guia, nunca o conteúdo genérico do banco de imagem.

Uso:
    python aplicar_tela.py foto.jpg saida.jpg --tela print.png \
        --quad "x1,y1 x2,y2 x3,y3 x4,y4" [--raio 0.06] [--notch] [--pele] [--blur 0] \
        [--excluir "x1,y1 x2,y2 ..."]

    O quad são os quatro cantos da área visível da tela, em pixels da foto, na ordem
    topo-esquerdo, topo-direito, baixo-direito, baixo-esquerdo (sentido horário a partir
    do canto que fica no alto da tela do aparelho, não da foto).

    --pele      preserva dedos que cobrem a borda da tela (detecção de tom de pele)
    --notch     preserva o entalhe do topo de iPhone
    --blur      desfoca o print, para telas fora de foco no fundo da foto
    --pele-faixa  com --pele, protege só a pele a até N px da borda da tela
    --topo      fração da largura acrescentada no topo do print, como status bar
    --excluir   polígono que nunca recebe o print (ex.: um celular na frente do notebook);
                pode repetir

Os presets das fotos que já vêm com o plugin estão em telas.json, e
`python aplicar_tela.py --preset <nome>` refaz a composição a partir deles.
"""
import argparse
import json
import os
import sys

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter

AQUI = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(AQUI, '..', 'assets')


def _pts(txt):
    return [tuple(float(v) for v in p.split(',')) for p in txt.split()]


def _coefs(dst, src):
    """Coeficientes de Image.transform(PERSPECTIVE): mapeia ponto de saída -> entrada."""
    m = []
    for (x, y), (u, v) in zip(dst, src):
        m.append([x, y, 1, 0, 0, 0, -u * x, -u * y])
        m.append([0, 0, 0, x, y, 1, -v * x, -v * y])
    return np.linalg.solve(np.array(m), np.array(src).reshape(8)).tolist()


def _dist(a, b):
    return ((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2) ** 0.5


def ajustar_proporcao(tela, quad, fundo=(245, 244, 242)):
    """Corta ou completa o print para a proporção da tela, sem distorcer."""
    larg = (_dist(quad[0], quad[1]) + _dist(quad[3], quad[2])) / 2
    alt = (_dist(quad[0], quad[3]) + _dist(quad[1], quad[2])) / 2
    alvo = alt / larg
    w, h = tela.size
    h_alvo = int(round(w * alvo))
    if h_alvo <= h:
        return tela.crop((0, 0, w, h_alvo))
    nova = Image.new('RGB', (w, h_alvo), fundo)
    nova.paste(tela, (0, 0))
    return nova


def aplicar(foto, tela, quad, raio=0.06, notch=False, pele=False, blur=0, excluir=(),
            pele_faixa=0, topo=0.0):
    foto = foto.convert('RGB')
    tela = tela.convert('RGB')
    if topo:
        # faixa de status bar: o entalhe não pode comer o logo do site
        cor = tela.getpixel((2, 2))
        alta = Image.new('RGB', (tela.width, tela.height + int(tela.width * topo)), cor)
        alta.paste(tela, (0, int(tela.width * topo)))
        tela = alta
    tela = ajustar_proporcao(tela, quad)
    w, h = tela.size

    # máscara no espaço da tela: cantos arredondados e entalhe
    m = Image.new('L', (w, h), 0)
    d = ImageDraw.Draw(m)
    d.rounded_rectangle((0, 0, w - 1, h - 1), radius=int(w * raio), fill=255)
    if notch:
        nw, nh = int(w * 0.50), int(w * 0.075)
        d.rounded_rectangle(((w - nw) // 2, -nh, (w + nw) // 2, nh), radius=nh // 2, fill=0)

    src = [(0, 0), (w, 0), (w, h), (0, h)]
    co = _coefs(quad, src)
    plano = tela.transform(foto.size, Image.PERSPECTIVE, co, Image.BICUBIC)
    mplano = m.transform(foto.size, Image.PERSPECTIVE, co, Image.BICUBIC)
    if blur:
        plano = plano.filter(ImageFilter.GaussianBlur(blur))
        mplano = mplano.filter(ImageFilter.GaussianBlur(blur / 2))

    if pele or excluir:
        prot = Image.new('L', foto.size, 0)
        if pele:
            a = np.asarray(foto).astype(int)
            r, g, b = a[..., 0], a[..., 1], a[..., 2]
            skin = (r > 50) & (r > g) & (g > b) & (r - b > 30) & (r - g < 90)
            prot = Image.fromarray((skin * 255).astype('uint8'))
            if pele_faixa:
                # só protege pele perto da borda: no miolo da tela, tom de pele é do print antigo
                cx = sum(q[0] for q in quad) / 4
                cy = sum(q[1] for q in quad) / 4
                miolo = []
                for x, y in quad:
                    dd = _dist((x, y), (cx, cy))
                    k = max(0.0, 1 - pele_faixa * 1.41 / dd)
                    miolo.append((cx + (x - cx) * k, cy + (y - cy) * k))
                ImageDraw.Draw(prot).polygon(miolo, fill=0)
            prot = prot.filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(2))
        dp = ImageDraw.Draw(prot)
        for poly in excluir:
            dp.polygon(poly, fill=255)
        mplano = ImageChops.subtract(mplano, prot)

    # leve reflexo de vidro para o print não parecer colado
    brilho = Image.new('L', foto.size, 0)
    ImageDraw.Draw(brilho).polygon([quad[0], quad[1], ((quad[1][0] + quad[2][0]) / 2, (quad[1][1] + quad[2][1]) / 2)], fill=18)
    brilho = brilho.filter(ImageFilter.GaussianBlur(40))
    plano = Image.composite(Image.new('RGB', foto.size, (255, 255, 255)), plano, brilho)

    return Image.composite(plano, foto, mplano)


def _caminho(rel):
    return rel if os.path.isabs(rel) else os.path.normpath(os.path.join(ASSETS, rel))


def rodar_preset(nome):
    presets = json.load(open(os.path.join(AQUI, 'telas.json'), encoding='utf-8'))
    p = presets[nome]
    img = Image.open(_caminho(p['foto']))
    for camada in p['camadas']:
        img = aplicar(img, Image.open(_caminho(camada['tela'])), [tuple(q) for q in camada['quad']],
                      raio=camada.get('raio', 0.06), notch=camada.get('notch', False),
                      pele=camada.get('pele', False), blur=camada.get('blur', 0),
                      excluir=[[tuple(q) for q in e] for e in camada.get('excluir', [])],
                      pele_faixa=camada.get('pele_faixa', 0), topo=camada.get('topo', 0.0))
    saida = _caminho(p['saida'])
    img.save(saida, quality=86, optimize=True)
    print('ok', saida)


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('foto', nargs='?')
    ap.add_argument('saida', nargs='?')
    ap.add_argument('--preset')
    ap.add_argument('--tela')
    ap.add_argument('--quad')
    ap.add_argument('--raio', type=float, default=0.06)
    ap.add_argument('--notch', action='store_true')
    ap.add_argument('--pele', action='store_true')
    ap.add_argument('--blur', type=float, default=0)
    ap.add_argument('--pele-faixa', type=float, default=0)
    ap.add_argument('--topo', type=float, default=0.0)
    ap.add_argument('--excluir', action='append', default=[])
    a = ap.parse_args()
    if a.preset:
        rodar_preset(a.preset)
        sys.exit()
    out = aplicar(Image.open(a.foto), Image.open(a.tela), _pts(a.quad), a.raio, a.notch, a.pele,
                  a.blur, [_pts(e) for e in a.excluir], a.pele_faixa, a.topo)
    out.save(a.saida, quality=86, optimize=True)
    print('ok', a.saida)
