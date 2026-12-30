"""Mass assignment: la modifica del profilo."""

from flask import Blueprint, current_app, jsonify, redirect, render_template, request, session

bp = Blueprint('p13', __name__)

INIZIO = {'nome': 'Mario', 'telefono': '055 0100200', 'email': 'mario@example.it', 'ruolo': 'cliente'}


@bp.get('/account')
def account():
    profilo = session.setdefault('profilo', INIZIO)
    flag = current_app.config['FLAG'] if profilo['ruolo'] == 'admin' else None
    return render_template('p13.html', titolo='Il tuo account', p=profilo, flag=flag)


@bp.get('/account/ricomincia')
def ricomincia():
    session.clear()
    return redirect('/account')


@bp.get('/account/api/profilo')
def leggi():
    return jsonify(session.setdefault('profilo', INIZIO))


@bp.patch('/account/api/profilo')
def modifica():
    dati = request.get_json(silent=True)
    if not isinstance(dati, dict):
        return jsonify(errore='Serve un oggetto JSON.'), 400
    profilo = dict(session.get('profilo', INIZIO))
    # VULNERABILE: si copia nel profilo ogni campo che esiste, anche quelli che il form non mostra.
    # Quelli che non esistono si ignorano in silenzio: la risposta è 200 in tutti e due i casi.
    for campo, valore in dati.items():
        if campo in profilo:
            profilo[campo] = str(valore)[:80]
    session['profilo'] = profilo
    return jsonify(ok=True)
