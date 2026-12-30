"""Segreti esposti: la copia della configurazione dimenticata nella cartella pubblica."""

import hmac

from flask import Blueprint, Response, current_app, jsonify, render_template, request

bp = Blueprint('p17', __name__)

CHIAVE_PUBBLICA = 'acme-pubblica-7d1f20'
CHIAVE_PRIVATA = 'acme-privata-c94e07b2a6'

COPIA = f"""# copia fatta prima della migrazione, da cancellare
AMBIENTE=produzione
DATABASE_HOST=db.acme.example.it
MAGAZZINO_CHIAVE_PUBBLICA={CHIAVE_PUBBLICA}
MAGAZZINO_CHIAVE_PRIVATA={CHIAVE_PRIVATA}
"""


@bp.get('/magazzino')
def magazzino():
    return render_template('p17.html', titolo='Il magazzino', pubblica=CHIAVE_PUBBLICA)


@bp.get('/.env.bak')
def copia():
    # VULNERABILE: la copia sta nella cartella pubblica, e chiunque ne scriva il nome la scarica.
    return Response(COPIA, mimetype='text/plain')


@bp.get('/api/magazzino')
def api():
    chiave = request.headers.get('X-Api-Key') or request.args.get('chiave', '')
    if hmac.compare_digest(chiave.encode(), CHIAVE_PRIVATA.encode()):
        return jsonify(scorte={'Zaino Quota': 14, 'Scarpe Sentiero': 32}, costi_di_acquisto={'Zaino Quota': 41, 'Scarpe Sentiero': 37}, flag=current_app.config['FLAG'])
    if hmac.compare_digest(chiave.encode(), CHIAVE_PUBBLICA.encode()):
        return jsonify(disponibili=['Zaino Quota', 'Scarpe Sentiero'], nota='Con la chiave pubblica vedi soltanto che cosa è disponibile.')
    return jsonify(errore='Serve una chiave valida, nell’header X-Api-Key oppure nel parametro «chiave».'), 401
