"""Traz um mosaico ou grafismo em SVG (exportado do Illustrator, Figma ou PowerPoint)
para assets/mosaicos/, sem redesenhar nada.

    python importar_svg.py arquivo.svg nome [--celula 121.9] [--girar] [--transpor]
                           [--de-x N] [--contorno]

--celula    lado de uma célula do mosaico, na unidade do SVG
--girar     gira 90 graus no sentido horário (composição deitada vira faixa vertical)
--transpor  troca x por y (o "girar + espelhar" do PowerPoint)
--de-x      descarta o que está à esquerda deste x (recorte por célula inteira)
--contorno  grafismo de linha: só o traço, sem preenchimento

Aceita rect, circle e path com comandos absolutos M L H V C Z.
"""
import argparse
import json
import os
import re

from lxml import etree

SAIDA = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'mosaicos'))
CEL = 121.6                      # célula padrão do gerador (MOSAICO_CEL_PT)
KAPPA = 0.5522847498


def caminho(d):
    ops, x, y = [], 0.0, 0.0
    for cmd, args in re.findall(r'([A-Za-z])([^A-Za-z]*(?:e-?\d+[^A-Za-z]*)*)', d):
        v = [float(n) for n in re.findall(r'-?\d*\.?\d+(?:e-?\d+)?', args)]
        if cmd == 'Z' or cmd == 'z':
            ops.append(['Z'])
        elif cmd == 'M':
            for i in range(0, len(v), 2):
                ops.append(['M' if i == 0 else 'L', v[i], v[i + 1]])
            x, y = v[-2:]
        elif cmd == 'L':
            for i in range(0, len(v), 2):
                ops.append(['L', v[i], v[i + 1]])
            x, y = v[-2:]
        elif cmd in 'HV':
            for n in v:
                x, y = (n, y) if cmd == 'H' else (x, n)
                ops.append(['L', x, y])
        elif cmd == 'C':
            for i in range(0, len(v), 6):
                ops.append(['C'] + v[i:i + 6])
            x, y = v[-2:]
        else:
            raise SystemExit(f'comando de caminho não aceito: {cmd}. Exporte o SVG com coordenadas absolutas.')
    return ops


def ret(x, y, w, h, r=0.0):
    r = min(r, w / 2, h / 2)
    if not r:
        return [['M', x, y], ['L', x + w, y], ['L', x + w, y + h], ['L', x, y + h], ['Z']]
    k = r * (1 - KAPPA)
    return [['M', x + r, y], ['L', x + w - r, y], ['C', x + w - k, y, x + w, y + k, x + w, y + r],
            ['L', x + w, y + h - r], ['C', x + w, y + h - k, x + w - k, y + h, x + w - r, y + h],
            ['L', x + r, y + h], ['C', x + k, y + h, x, y + h - k, x, y + h - r],
            ['L', x, y + r], ['C', x, y + k, x + k, y, x + r, y], ['Z']]


def ler(arq, contorno=False):
    formas = []
    for e in etree.parse(arq).getroot().iter():
        if not isinstance(e.tag, str):
            continue
        t, a = etree.QName(e).localname, e.attrib
        if t == 'rect':
            d = ret(*(float(a.get(k, 0)) for k in ('x', 'y', 'width', 'height')), float(a.get('rx', 0)))
        elif t == 'circle':
            r = float(a['r'])
            d = ret(float(a['cx']) - r, float(a['cy']) - r, 2 * r, 2 * r, r)
        elif t == 'path':
            d = caminho(a['d'])
        else:
            continue
        cor = a.get('stroke' if contorno else 'fill', '#FFFFFF').lstrip('#').upper()
        formas.append({'cor': cor, 'd': d})
    return formas


def pontos(f):
    for op in f['d']:
        for i in range(1, len(op), 2):
            yield op[i], op[i + 1]


def mapear(formas, fn):
    for f in formas:
        for op in f['d']:
            for i in range(1, len(op), 2):
                op[i], op[i + 1] = fn(op[i], op[i + 1])


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('svg')
    p.add_argument('nome')
    p.add_argument('--celula', type=float, default=CEL)
    p.add_argument('--de-x', type=float, default=None)
    for op in ('girar', 'transpor', 'contorno'):
        p.add_argument('--' + op, action='store_true')
    a = p.parse_args()
    formas = ler(a.svg, a.contorno)
    if a.de_x is not None:
        formas = [f for f in formas if max(x for x, _ in pontos(f)) > a.de_x + a.celula * 0.1]
    if a.girar:
        mapear(formas, lambda x, y: (-y, x))
    if a.transpor:
        mapear(formas, lambda x, y: (y, x))
    pts = [q for f in formas for q in pontos(f)]
    x0, y0, k = min(q[0] for q in pts), min(q[1] for q in pts), CEL / a.celula
    mapear(formas, lambda x, y: (round((x - x0) * k, 3), round((y - y0) * k, 3)))
    pts = [q for f in formas for q in pontos(f)]
    comp = {'nome': a.nome, 'largura': max(q[0] for q in pts), 'altura': max(q[1] for q in pts), 'formas': formas}
    if a.contorno:
        comp['contorno'] = True
    with open(os.path.join(SAIDA, a.nome + '.json'), 'w', encoding='utf-8') as fh:
        json.dump(comp, fh, ensure_ascii=False)
    est = 'fill="none" stroke="#999" d="{d}"' if a.contorno else 'fill="#{c}" d="{d}"'
    corpo = ''.join('<path ' + est.format(c=f['cor'], d=' '.join(op[0] + ' '.join(map(str, op[1:])) for op in f['d']))
                    + '/>' for f in formas)
    with open(os.path.join(SAIDA, a.nome + '.svg'), 'w', encoding='utf-8') as fh:
        fh.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {comp["largura"]} {comp["altura"]}">{corpo}</svg>')
    print(f'{a.nome}: {comp["largura"] / CEL:.2f} x {comp["altura"] / CEL:.2f} células, {len(formas)} formas')


if __name__ == '__main__':
    main()
