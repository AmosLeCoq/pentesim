"""Fabrique PenteSim.exe.

1. télécharge three.js r160 et Leaflet 1.9.4 dans ./vendor s'ils manquent (une seule fois) ;
2. copie ../index.html (le jeu) et ../textures dans ./web en remplaçant le CDN par ./vendor (le jeu marche hors-ligne,
   sauf la création d'un lieu réel qui télécharge le relief et OpenStreetMap) ;
3. génère l'icône PenteSim.ico ;
4. empaquette le lanceur pentesim_app.py + ./web avec PyInstaller (un seul fichier .exe) ;
5. copie le résultat à côté de index.html.

Première fois (depuis ce dossier) :
    py -m venv .venv
    .venv\\Scripts\\python -m pip install pywebview pyinstaller
Ensuite :
    .venv\\Scripts\\python build.py
"""
import os
import shutil
import struct
import subprocess
import sys
import urllib.request
import zlib

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, '..', 'index.html')
WEB = os.path.join(HERE, 'web')
VENDOR = os.path.join(HERE, 'vendor')
ICON = os.path.join(HERE, 'PenteSim.ico')
CDN = 'https://cdn.jsdelivr.net/npm/three@0.160.0/'
LEAFLET = 'https://cdn.jsdelivr.net/npm/leaflet@1.9.4/dist/'   # carte de création des lieux réels
VENDOR_FILES = {
    'three.module.js': CDN + 'build/three.module.js',
    'jsm/objects/Sky.js': CDN + 'examples/jsm/objects/Sky.js',
    'jsm/utils/BufferGeometryUtils.js': CDN + 'examples/jsm/utils/BufferGeometryUtils.js',
    'jsm/csm/CSM.js': CDN + 'examples/jsm/csm/CSM.js',   # ombres en cascade
    'jsm/csm/CSMFrustum.js': CDN + 'examples/jsm/csm/CSMFrustum.js',
    'jsm/csm/CSMShader.js': CDN + 'examples/jsm/csm/CSMShader.js',
    'leaflet/leaflet.js': LEAFLET + 'leaflet.js',
    'leaflet/leaflet.css': LEAFLET + 'leaflet.css',
}


def fetch_vendor():
    for local, url in VENDOR_FILES.items():
        dest = os.path.join(VENDOR, *local.split('/'))
        if os.path.exists(dest):
            continue
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        print('Téléchargement de', url)
        urllib.request.urlretrieve(url, dest)


def make_web():
    fetch_vendor()
    if os.path.isdir(WEB):
        shutil.rmtree(WEB)
    os.makedirs(WEB)
    html = open(SRC, encoding='utf-8').read()
    out = (html.replace(CDN + 'build/three.module.js', './vendor/three.module.js').replace(CDN + 'examples/jsm/', './vendor/jsm/')
           .replace(LEAFLET, './vendor/leaflet/'))
    if out == html or 'cdn.jsdelivr' in out:
        raise SystemExit("Impossible de remplacer les adresses de three.js / Leaflet dans index.html")
    with open(os.path.join(WEB, 'PenteSim.html'), 'w', encoding='utf-8', newline='\n') as f:
        f.write(out)
    shutil.copytree(os.path.join(HERE, 'vendor'), os.path.join(WEB, 'vendor'))
    shutil.copytree(os.path.join(HERE, '..', 'textures'), os.path.join(WEB, 'textures'))   # photos du sol


# ---------- icône : silhouette de planeur blanche sur carré orange arrondi ----------
def _pixel(x, y):
    """Couleur RGBA d'un point (x, y) dans [0,1]²."""
    r = 0.18
    dx, dy = max(abs(x - 0.5) - (0.5 - r), 0), max(abs(y - 0.5) - (0.5 - r), 0)
    if dx * dx + dy * dy > r * r:
        return (0, 0, 0, 0)
    t = y
    bg = (int(255), int(160 - 50 * t), int(80 - 60 * t), 255)
    u = x - 0.5
    span = 0.43
    wing = abs(u) < span and abs(y - (0.40 - 0.05 * (abs(u) / span) ** 2)) < 0.045 * (1 - 0.55 * abs(u) / span)
    fuse = abs(u) < 0.032 * (1.3 if y < 0.35 else 0.8) and 0.16 < y < 0.86
    stab = abs(u) < 0.15 and abs(y - 0.81) < 0.028
    nose = (u * u) / (0.032 ** 2) + ((y - 0.16) ** 2) / (0.05 ** 2) < 1
    if wing or fuse or stab or nose:
        return (255, 255, 255, 255)
    return bg


def _png(size, ss=4):
    rows = []
    for j in range(size):
        row = bytearray([0])
        for i in range(size):
            acc = [0, 0, 0, 0]
            for a in range(ss):
                for b in range(ss):
                    p = _pixel((i + (a + 0.5) / ss) / size, (j + (b + 0.5) / ss) / size)
                    w = p[3] / 255
                    acc[0] += p[0] * w; acc[1] += p[1] * w; acc[2] += p[2] * w; acc[3] += p[3]
            n = ss * ss
            alpha = acc[3] / n
            k = (acc[3] / 255) or 1
            row += bytes([int(acc[0] / k), int(acc[1] / k), int(acc[2] / k), int(alpha)])
        rows.append(bytes(row))

    def chunk(tag, data):
        return struct.pack('>I', len(data)) + tag + data + struct.pack('>I', zlib.crc32(tag + data) & 0xffffffff)
    ihdr = struct.pack('>IIBBBBB', size, size, 8, 6, 0, 0, 0)
    return b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', ihdr) + chunk(b'IDAT', zlib.compress(b''.join(rows), 9)) + chunk(b'IEND', b'')


def make_icon():
    sizes = [16, 32, 48, 256]
    pngs = [_png(s) for s in sizes]
    head = struct.pack('<HHH', 0, 1, len(sizes))
    offset = 6 + 16 * len(sizes)
    entries = b''
    for s, data in zip(sizes, pngs):
        entries += struct.pack('<BBBBHHII', s % 256, s % 256, 0, 0, 1, 32, len(data), offset)
        offset += len(data)
    with open(ICON, 'wb') as f:
        f.write(head + entries + b''.join(pngs))


def build():
    make_web()
    make_icon()
    cmd = [sys.executable, '-m', 'PyInstaller', '--noconfirm', '--clean', '--onefile', '--windowed',
           '--name', 'PenteSim', '--icon', ICON,
           '--add-data', f'{WEB}{os.pathsep}web', '--add-data', f'{ICON}{os.pathsep}.',
           os.path.join(HERE, 'pentesim_app.py')]
    subprocess.check_call(cmd, cwd=HERE)
    shutil.copy(os.path.join(HERE, 'dist', 'PenteSim.exe'), os.path.join(HERE, '..', 'PenteSim.exe'))
    print('OK :', os.path.normpath(os.path.join(HERE, '..', 'PenteSim.exe')))


if __name__ == '__main__':
    build()
