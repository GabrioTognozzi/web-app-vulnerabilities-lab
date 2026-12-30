"""Il negozio ACME. Un processo serve un laboratorio solo: quello scritto in LAB."""

import importlib
import os
import secrets
import threading

from flask import Flask, render_template
from waitress import serve

LAB = os.environ['LAB']

app = Flask(__name__)
app.secret_key = secrets.token_hex(32)
# Tutti i laboratori stanno sullo stesso indirizzo: ognuno ha il suo cookie.
app.config['SESSION_COOKIE_NAME'] = f'sessione_{LAB}'
app.config['FLAG'] = os.environ.get('LAB_FLAG', '')

modulo = importlib.import_module(f'lab.{LAB}')
app.register_blueprint(modulo.bp)


@app.errorhandler(404)
def non_trovata(_):
    return render_template('errore.html', titolo='Pagina non trovata', testo='Questo indirizzo nel negozio non c’è.'), 404


@app.errorhandler(500)
def guasto(_):
    return render_template('errore.html', titolo='Qualcosa è andato storto', testo='Riprova fra poco.'), 500


if __name__ == '__main__':
    # Un laboratorio può avere un secondo servizio, per esempio un pannello interno.
    if hasattr(modulo, 'accanto'):
        threading.Thread(target=modulo.accanto, args=(app.config['FLAG'],), daemon=True).start()
    serve(app, host='0.0.0.0', port=8000, threads=8, ident='ACME')
