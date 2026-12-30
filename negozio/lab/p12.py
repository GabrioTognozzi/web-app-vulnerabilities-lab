"""IDOR: le fatture dei clienti."""

from flask import Blueprint, abort, current_app, flash, redirect, render_template, request, session

bp = Blueprint('p12', __name__)

ANNA = {'nome': 'Anna', 'email': 'anna@example.it', 'password': 'camomilla'}
FATTURE = {
    1001: {'cliente': 'Anna', 'data': '3 dicembre 2026', 'prodotto': 'Zaino Quota', 'totale': 100},
    1002: {'cliente': 'Bruno', 'data': '4 dicembre 2026', 'prodotto': 'Scarpe Sentiero', 'totale': 90},
}


@bp.route('/fatture', methods=['GET', 'POST'])
def fatture():
    if request.method == 'POST':
        if (request.form.get('email'), request.form.get('password')) == (ANNA['email'], ANNA['password']):
            session['cliente'] = ANNA['nome']
            return redirect('/fatture')
        flash('Email o password sbagliate.')
    cliente = session.get('cliente')
    mie = {n: f for n, f in FATTURE.items() if f['cliente'] == cliente}
    return render_template('p12.html', titolo='Le tue fatture', cliente=cliente, anna=ANNA, fatture=mie)


@bp.get('/fatture/<int:numero>')
def fattura(numero):
    if 'cliente' not in session:
        return redirect('/fatture')
    # VULNERABILE: la fattura si cerca per numero, senza verificare di chi è.
    trovata = FATTURE.get(numero) or abort(404)
    flag = current_app.config['FLAG'] if trovata['cliente'] != session['cliente'] else None
    return render_template('p12_fattura.html', titolo=f'Fattura {numero}', f=trovata, cliente=session['cliente'], flag=flag)
