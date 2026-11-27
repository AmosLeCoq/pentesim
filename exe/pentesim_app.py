"""PenteSim RC — lanceur Windows.

Sert le jeu (copie hors-ligne dans ./web) sur un petit serveur local et l'ouvre dans une
fenêtre WebView2 (moteur Edge/Chromium intégré à Windows) : radios USB et manettes
fonctionnent comme dans Chrome. Les réglages et records sont conservés dans
%APPDATA%\\PenteSim.
"""
import functools
import http.server
import os
import sys
import threading

import webview

APP = 'PenteSim RC'
PORTS = (47815, 47816, 47817, 0)   # port fixe = mêmes réglages à chaque lancement


def resource(*parts):
    base = getattr(sys, '_MEIPASS', os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base, *parts)


class Handler(http.server.SimpleHTTPRequestHandler):
    # types MIME forcés : sous Windows le registre peut annoncer .js en text/plain (modules refusés)
    extensions_map = {**http.server.SimpleHTTPRequestHandler.extensions_map,
                      '.js': 'text/javascript', '.mjs': 'text/javascript', '.html': 'text/html; charset=utf-8'}

    def end_headers(self):
        self.send_header('Cache-Control', 'no-store')
        super().end_headers()

    def log_message(self, *args):
        pass


def serve(folder):
    handler = functools.partial(Handler, directory=folder)
    for port in PORTS:
        try:
            srv = http.server.ThreadingHTTPServer(('127.0.0.1', port), handler)
            break
        except OSError:
            continue
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv.server_address[1]


class Api:
    """Fonctions appelables depuis le jeu (window.pywebview.api.*)."""

    def toggle_fullscreen(self):
        webview.windows[0].toggle_fullscreen()


def main():
    port = serve(resource('web'))
    data = os.path.join(os.environ.get('APPDATA') or os.path.expanduser('~'), 'PenteSim')
    os.makedirs(data, exist_ok=True)
    webview.create_window(APP, f'http://127.0.0.1:{port}/PenteSim.html', width=1440, height=900,
                          min_size=(960, 600), js_api=Api(), background_color='#0b1220')
    icon = resource('PenteSim.ico')
    webview.start(private_mode=False, storage_path=data, icon=icon if os.path.exists(icon) else None)


if __name__ == '__main__':
    main()
