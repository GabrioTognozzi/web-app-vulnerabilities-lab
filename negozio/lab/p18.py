"""La catena: un commento dimenticato, un path traversal, una password, una template injection."""

import pathlib

from flask import Blueprint, Response, flash, redirect, render_template, render_template_string, request, session

bp = Blueprint('p18', __name__)

CARTELLA = '/app/documenti'
MODELLO = 'Ciao {{ nome }}, il tuo ordine {{ ordine }} è partito.'


def credenziali():
    righe = pathlib.Path('/app/config/redazione.env').read_text().split()
    dati = dict(r.split('=', 1) for r in righe)
    return dati['REDAZIONE_UTENTE'], dati['REDAZIONE_PASSWORD']


@bp.get('/assistenza')
def assistenza():
    documenti = sorted(p.name for p in pathlib.Path(CARTELLA).iterdir())
    return render_template('p18.html', titolo='Assistenza', documenti=documenti)


@bp.get('/assistenza/documento')
def documento():
    # VULNERABILE, secondo anello: il nome arriva dall'utente, e può uscire dalla cartella.
    percorso = CARTELLA + '/' + request.args.get('nome', '')
    try:
        testo = pathlib.Path(percorso).read_text(errors='replace')
    except (OSError, ValueError):
        return render_template('errore.html', titolo='Documento non trovato', testo='Questo documento non c’è.'), 404
    return Response(testo, mimetype='text/plain')


@bp.route('/redazione', methods=['GET', 'POST'])
def redazione():
    if request.method == 'POST':
        if (request.form.get('utente'), request.form.get('password')) == credenziali():
            session['redazione'] = True
            return redirect('/redazione/modello')
        flash('Utente o password sbagliati.')
    return render_template('p18_accesso.html', titolo='Redazione')


@bp.route('/redazione/modello', methods=['GET', 'POST'])
def modello():
    if not session.get('redazione'):
        return redirect('/redazione')
    testo = request.form.get('modello', MODELLO)
    try:
        # VULNERABILE, ultimo anello: chi scrive il modello scrive codice che il server esegue.
        anteprima = render_template_string(testo, nome='Mario', ordine=501)
    except Exception as e:
        anteprima = f'Errore nel modello: {e}'
    return render_template('p18_modello.html', titolo='Il modello dell’email', testo=testo, anteprima=anteprima[:20000])
