"""Broken business logic: il carrello."""

from flask import Blueprint, current_app, flash, redirect, render_template, request, session

from .prodotti import PRODOTTI

bp = Blueprint('p15', __name__)

CREDITO = 20
ZAINO = 1


def righe():
    return [(p, q, p['prezzo'] * q) for p in PRODOTTI if (q := session.get('carrello', {}).get(str(p['id']), 0))]


@bp.get('/carrello')
def carrello():
    r = righe()
    return render_template('p15.html', titolo='Il tuo carrello', prodotti=PRODOTTI, righe=r, totale=sum(x[2] for x in r), credito=CREDITO)


@bp.post('/carrello/aggiungi')
def aggiungi():
    try:
        prodotto, quantita = int(request.form['prodotto']), int(request.form['quantita'])
    except (KeyError, ValueError):
        flash('Scegli un prodotto e una quantità.')
        return redirect('/carrello')
    if any(p['id'] == prodotto for p in PRODOTTI) and abs(quantita) <= 1000:
        # VULNERABILE: il minimo di 1 lo impone soltanto il form. Il server accetta anche un numero negativo.
        carrello = dict(session.get('carrello', {}))
        carrello[str(prodotto)] = carrello.get(str(prodotto), 0) + quantita
        session['carrello'] = carrello
    return redirect('/carrello')


@bp.post('/carrello/svuota')
def svuota():
    session.clear()
    return redirect('/carrello')


@bp.post('/carrello/paga')
def paga():
    r = righe()
    totale = sum(x[2] for x in r)
    if not r:
        flash('Il carrello è vuoto.')
    elif totale > CREDITO:
        flash(f'Il totale è {totale} €, ma il tuo credito è di {CREDITO} €.')
    elif totale < 0:
        flash('Il totale non può essere negativo.')
    else:
        preso = session.get('carrello', {}).get(str(ZAINO), 0) > 0
        session.clear()
        return render_template('p15_ordine.html', titolo='Ordine confermato', totale=totale, flag=current_app.config['FLAG'] if preso else None)
    return redirect('/carrello')
