"""Autorizzazione debole: il gestionale interno, con un account in sola lettura."""

from flask import Blueprint, current_app, flash, jsonify, redirect, render_template, request, send_from_directory, session

bp = Blueprint('p11', __name__)

UTENTE = {'id': 7, 'nome': 'Sara', 'email': 'sara@acme.example.it', 'password': 'sola-lettura'}
ORDINI = [
    {'id': 501, 'cliente': 'Mario', 'prodotto': 'Scarpe Sentiero', 'stato': 'spedito'},
    {'id': 502, 'cliente': 'Anna', 'prodotto': 'Zaino Quota', 'stato': 'in preparazione'},
    {'id': 503, 'cliente': 'Bruno', 'prodotto': 'Tazza Bivacco', 'stato': 'in preparazione'},
]


def senza_login():
    return jsonify(errore='Prima devi accedere.'), 401


@bp.route('/gestione', methods=['GET', 'POST'])
def gestione():
    if request.method == 'POST':
        if (request.form.get('email'), request.form.get('password')) == (UTENTE['email'], UTENTE['password']):
            session['ruolo'] = 'lettura'
            return redirect('/gestione')
        flash('Email o password sbagliate.')
    return render_template('p11.html', titolo='Gestionale', utente=UTENTE, ruolo=session.get('ruolo'))


@bp.get('/gestione/esci')
def esci():
    session.clear()
    return redirect('/gestione')


@bp.get('/gestione/app.js')
def javascript():
    return send_from_directory('/app/static', 'gestione.js')


@bp.get('/gestione/api/ordini')
def ordini():
    if 'ruolo' not in session:
        return senza_login()
    cancellati = session.get('cancellati', [])
    return jsonify([o for o in ORDINI if o['id'] not in cancellati])


@bp.delete('/gestione/api/ordini/<int:id>')
def cancella(id):
    if 'ruolo' not in session:
        return senza_login()
    # VULNERABILE: si controlla che l'utente abbia fatto il login, non che possa cancellare.
    session['cancellati'] = [*session.get('cancellati', []), id]
    return jsonify(ok=True, cancellato=id)


@bp.put('/gestione/api/utenti/<int:id>/ruolo')
def cambia_ruolo(id):
    if 'ruolo' not in session:
        return senza_login()
    ruolo = (request.get_json(silent=True) or {}).get('ruolo')
    if ruolo not in ('lettura', 'admin'):
        return jsonify(errore='Il ruolo può essere «lettura» oppure «admin».'), 400
    if id != UTENTE['id']:
        return jsonify(errore='Utente non trovato.'), 404
    # VULNERABILE: chiunque abbia un account può assegnare i ruoli, anche a sé stesso.
    session['ruolo'] = ruolo
    return jsonify(ok=True, id=id, ruolo=ruolo)


@bp.get('/gestione/amministrazione')
def amministrazione():
    if session.get('ruolo') != 'admin':
        return render_template('errore.html', titolo='Accesso negato', testo='Questa pagina è riservata agli amministratori.'), 403
    return render_template('p11_admin.html', titolo='Amministrazione', flag=current_app.config['FLAG'])
