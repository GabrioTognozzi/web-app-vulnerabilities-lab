"""Server-Side Request Forgery: importare la foto di un prodotto da una URL."""

import http.server
import urllib.error
import urllib.request

from flask import Blueprint, render_template, request

bp = Blueprint('p07', __name__)


@bp.route('/importa', methods=['GET', 'POST'])
def importa():
    url = request.form.get('url', '').strip()
    esito = errore = None
    if url and not url.lower().startswith(('http://', 'https://')):
        errore = 'L’indirizzo deve cominciare con http:// oppure https://.'
    elif url:
        try:
            # VULNERABILE: la destinazione la sceglie l'utente, e la richiesta parte dal server.
            with urllib.request.urlopen(url, timeout=4) as r:
                esito = {'stato': r.status, 'tipo': r.headers.get('Content-Type', 'sconosciuto'), 'corpo': r.read(20000).decode('utf-8', 'replace')}
        except urllib.error.HTTPError as e:
            esito = {'stato': e.code, 'tipo': e.headers.get('Content-Type', 'sconosciuto'), 'corpo': e.read(20000).decode('utf-8', 'replace')}
        except Exception as e:
            errore = f'Il server non è riuscito a scaricare la foto: {getattr(e, "reason", None) or e}'
    return render_template('p07.html', titolo='Importa una foto', url=url, esito=esito, errore=errore)


def accanto(flag):
    """Il pannello interno: ascolta solo su localhost, quindi dal browser dello studente non ci si arriva."""

    class Pannello(http.server.BaseHTTPRequestHandler):
        def do_GET(self):
            self.send_response(200)
            self.send_header('Content-Type', 'text/plain; charset=utf-8')
            self.end_headers()
            self.wfile.write(f'Pannello interno di ACME\nVisibile solo da questo server, senza password.\n\nFlag: {flag}\n'.encode())

        def log_message(self, *_):
            pass

    http.server.ThreadingHTTPServer(('127.0.0.1', 9000), Pannello).serve_forever()
