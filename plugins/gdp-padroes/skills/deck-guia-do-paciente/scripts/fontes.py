"""Garante as fontes do KV do Guia do Paciente em quem gera e em quem abre o deck.

    python fontes.py                     confere e instala o que faltar
    python fontes.py --checar            só confere (sai com código 1 se faltar)
    python fontes.py --quark arq.otf     instala o arquivo da GC Quark que o time de marca enviou
    python fontes.py --pacote pasta      grava o zip de fontes para mandar junto com o deck
    python fontes.py --conferir deck.pptx|deck.pdf   acusa fonte fora do KV ou trocada

Inter Tight e Playfair Display vêm com a skill (licença OFL, em assets/fontes/). A GC
Quark é comercial: não é distribuída aqui. Se o arquivo estiver em Downloads, na Mesa ou
em Documentos, solto ou dentro de um zip, ele é encontrado e instalado.

Só usa a biblioteca padrão do Python.
"""
import os
import platform
import re
import shutil
import struct
import subprocess
import sys
import zipfile
import zlib

ORIGEM = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'fontes'))
CASA = os.path.expanduser('~')
SO = platform.system()
QUARK = 'GC Quark'
# nomes que o PowerPoint enxerga, usados pelo gerador
LIVRES = ['Inter Tight', 'Inter Tight Light', 'Inter Tight Medium', 'Inter Tight SemiBold', 'Inter Tight ExtraBold',
          'Playfair Display', 'Playfair Display Medium', 'Playfair Display SemiBold', 'Playfair Display Black']
KV = re.compile(r'^(GC ?Quark|Inter ?Tight|Playfair ?Display)', re.I)

if SO == 'Darwin':
    DESTINO = os.path.join(CASA, 'Library', 'Fonts')
    PASTAS = [DESTINO, '/Library/Fonts']
elif SO == 'Windows':
    DESTINO = os.path.join(os.environ.get('LOCALAPPDATA', CASA), 'Microsoft', 'Windows', 'Fonts')
    PASTAS = [DESTINO, os.path.join(os.environ.get('WINDIR', r'C:\Windows'), 'Fonts')]
else:
    DESTINO = os.path.join(CASA, '.local', 'share', 'fonts')
    PASTAS = [DESTINO, os.path.join(CASA, '.fonts'), '/usr/share/fonts', '/usr/local/share/fonts']


def familia(dados):
    """Nome da família (name ID 1), lido da tabela 'name' do arquivo."""
    try:
        n = struct.unpack('>H', dados[4:6])[0]
        for i in range(n):
            tag, _, pos, tam = struct.unpack('>4sIII', dados[12 + 16 * i:28 + 16 * i])
            if tag == b'name':
                t = dados[pos:pos + tam]
                qtd, base = struct.unpack('>HH', t[2:6])
                achado = None
                for j in range(qtd):
                    plat, _, _, nid, ln, off = struct.unpack('>6H', t[6 + 12 * j:18 + 12 * j])
                    if nid == 1:
                        txt = t[base + off:base + off + ln]
                        achado = txt.decode('utf-16-be' if plat in (0, 3) else 'latin-1', 'ignore')
                        if plat == 3:
                            break
                return achado
    except (struct.error, IndexError):
        pass
    return None


def instaladas():
    """{família: arquivo} das fontes do KV instaladas nesta máquina."""
    achou = {}
    for pasta in PASTAS:
        for raiz, _, arqs in os.walk(pasta):
            for a in arqs:
                if a.lower().endswith(('.ttf', '.otf')) and re.search(r'inter|playfair|quark', a, re.I):
                    p = os.path.join(raiz, a)
                    with open(p, 'rb') as f:
                        fam = familia(f.read())
                    if fam and KV.match(fam) and 'variablefont' not in a.lower():
                        achou.setdefault(fam, p)
    return achou


def faltando():
    tem = instaladas()
    return [f for f in LIVRES + [QUARK] if f not in tem]


def _gravar(nome, dados):
    os.makedirs(DESTINO, exist_ok=True)
    destino = os.path.join(DESTINO, os.path.basename(nome))
    if not os.path.exists(destino):              # nunca sobrescreve fonte que já está lá
        with open(destino, 'wb') as f:
            f.write(dados)
    if SO == 'Windows':
        import ctypes
        import winreg
        with winreg.CreateKey(winreg.HKEY_CURRENT_USER,
                              r'Software\Microsoft\Windows NT\CurrentVersion\Fonts') as k:
            titulo = os.path.splitext(os.path.basename(nome))[0] + ' (TrueType)'
            winreg.SetValueEx(k, titulo, 0, winreg.REG_SZ, destino)
        ctypes.windll.gdi32.AddFontResourceW(destino)
        ctypes.windll.user32.PostMessageW(0xFFFF, 0x001D, 0, 0)
    return destino


def achar_quark():
    """Procura o arquivo da GC Quark onde a pessoa costuma salvar. Devolve (nome, bytes)."""
    for pasta in ('Downloads', 'Desktop', 'Documents'):
        topo = os.path.join(CASA, pasta)
        for raiz, subs, arqs in os.walk(topo):
            if raiz[len(topo):].count(os.sep) >= 2:
                subs[:] = []
            subs[:] = [s for s in subs if not s.startswith('.') and s != 'node_modules']
            for a in arqs:
                p = os.path.join(raiz, a)
                try:
                    if re.search(r'quark.*\.(otf|ttf)$', a, re.I):
                        with open(p, 'rb') as f:
                            d = f.read()
                        if familia(d) == QUARK:
                            return a, d
                    elif re.search(r'(font|quark).*\.zip$', a, re.I):
                        with zipfile.ZipFile(p) as z:
                            for n in z.namelist():
                                if re.search(r'quark.*\.(otf|ttf)$', n, re.I) and '__MACOSX' not in n:
                                    d = z.read(n)
                                    if familia(d) == QUARK:
                                        return os.path.basename(n), d
                except (OSError, zipfile.BadZipFile, RuntimeError):
                    continue
    return None


def instalar():
    """Instala o que falta. Devolve (instaladas agora, ainda faltando)."""
    falta = faltando()
    novas = []
    if any(f in LIVRES for f in falta):
        for a in sorted(os.listdir(ORIGEM)):
            if a.lower().endswith('.ttf'):
                with open(os.path.join(ORIGEM, a), 'rb') as f:
                    d = f.read()
                if familia(d) in falta:
                    _gravar(a, d)
                    novas.append(a)
    if QUARK in falta:
        q = achar_quark()
        if q:
            _gravar(*q)
            novas.append(q[0])
    if novas and SO == 'Linux' and shutil.which('fc-cache'):
        subprocess.run(['fc-cache', '-f', DESTINO], check=False)
    return novas, faltando()


def garantir(aceitar_sem_quark=False):
    """Chamado pelo gerador antes de montar o deck. Não deixa gerar com fonte faltando."""
    novas, falta = instalar()
    if novas:
        print('fontes instaladas agora: ' + ', '.join(novas))
        print('ATENÇÃO: feche e abra o PowerPoint para ele enxergar as fontes novas.')
    if falta == [QUARK] and aceitar_sem_quark:
        print('aviso: sem GC Quark; títulos de display saem em Inter Tight ExtraBold.')
        return False
    if falta:
        msg = 'deck NÃO gerado, faltam fontes do KV: ' + ', '.join(falta)
        if QUARK in falta:
            msg += ('\nA GC Quark é comercial e não vem com a skill. Peça o arquivo gc-quark.otf ao time de marca,'
                    '\nsalve em Downloads e rode de novo (ou: python fontes.py --quark caminho.otf).'
                    '\nPara seguir sem ela, com Inter Tight no lugar: gerar_deck.py ... --sem-quark')
        raise SystemExit(msg)
    return True


LEIA = """INSTALE AS FONTES ANTES DE ABRIR O DECK

1. Feche o PowerPoint.
2. Abra este zip e extraia a pasta.
3. Mac: selecione todos os arquivos .ttf, dois cliques e "Instalar".
   Windows: selecione todos, botão direito e "Instalar".
4. Abra o deck de novo.

Sem estas fontes o PowerPoint troca o texto por Arial ou Calibri, e a apresentação
perde a identidade do Guia do Paciente.

O deck usa também a GC Quark (títulos de destaque e números). Ela tem licença comercial
e não vem neste pacote: peça o arquivo ao time de marca do Guia do Paciente.

Só vai ler, sem editar? Peça o PDF: nele as fontes já vão embutidas.
"""


def pacote(pasta, nome='Fontes - instale antes de abrir.zip'):
    destino = os.path.join(pasta, nome)
    with zipfile.ZipFile(destino, 'w', zipfile.ZIP_DEFLATED) as z:
        z.writestr('LEIA-ME.txt', LEIA)
        for a in sorted(os.listdir(ORIGEM)):
            z.write(os.path.join(ORIGEM, a), a)
    return destino


def fontes_do_arquivo(caminho):
    """Nomes de fonte usados num .pptx (slides e tema) ou embutidos num .pdf."""
    nomes = set()
    if caminho.lower().endswith('.pptx'):
        with zipfile.ZipFile(caminho) as z:
            for n in z.namelist():
                if re.match(r'ppt/(slides/slide\d+|theme/theme1)\.xml$', n):
                    xml = z.read(n).decode('utf-8', 'ignore')
                    xml = re.sub(r'<a:font script=.*?/>', '', xml)
                    nomes |= set(re.findall(r'<a:latin typeface="([^"]+)"', xml))
        return {n for n in nomes if not n.startswith('+')}
    with open(caminho, 'rb') as f:
        dados = f.read()
    blocos = [dados]
    for m in re.finditer(rb'stream\r?\n', dados):
        if dados[m.end():m.end() + 1] == b'\x78':
            try:
                b = zlib.decompressobj().decompress(dados[m.end():], 4_000_000)
                if b'/BaseFont' in b:
                    blocos.append(b)
            except zlib.error:
                pass
    for b in blocos:
        nomes |= {x.decode('latin-1').split('+')[-1] for x in re.findall(rb'/BaseFont\s*/([^\s/<>\[\]()]+)', b)}
    return nomes


def conferir(caminho):
    """Lista de problemas de fonte no arquivo (vazia = tudo no KV)."""
    usadas = fontes_do_arquivo(caminho)
    fora = sorted(n for n in usadas if not KV.match(n))
    prob = [f'fonte fora do KV: {n}' for n in fora]
    if caminho.lower().endswith('.pptx'):
        prob += [f'nome de fonte sem espaço, o PowerPoint troca por Calibri: {n}' for n in sorted(usadas)
                 if re.match(r'(InterTight|PlayfairDisplay|GCQuark)', n)]
    elif not any(KV.match(n) for n in usadas):
        prob.append('nenhuma fonte do KV no PDF: ele foi exportado numa máquina sem as fontes instaladas')
    return prob


def main():
    a = sys.argv[1:]
    if a[:1] == ['--conferir'] and len(a) > 1:
        prob = conferir(a[1])
        print('\n'.join(prob) if prob else 'fontes ok: só GC Quark, Inter Tight e Playfair Display')
        raise SystemExit(1 if prob else 0)
    if a[:1] == ['--pacote'] and len(a) > 1:
        print(pacote(a[1]))
        return
    if a[:1] == ['--quark'] and len(a) > 1:
        with open(a[1], 'rb') as f:
            d = f.read()
        if familia(d) != QUARK:
            raise SystemExit(f'este arquivo não é a GC Quark (família: {familia(d)})')
        print('instalada em ' + _gravar(a[1], d))
        return
    if a[:1] == ['--checar']:
        falta = faltando()
        print('faltam: ' + ', '.join(falta) if falta else 'fontes ok nesta máquina')
        raise SystemExit(1 if falta else 0)
    if a:
        raise SystemExit(__doc__)
    garantir()
    print('fontes ok nesta máquina')


if __name__ == '__main__':
    main()
