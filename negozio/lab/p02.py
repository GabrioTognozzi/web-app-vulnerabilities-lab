"""SQL injection: l'accesso all'area riservata."""

import sqlite3

from flask import Blueprint, current_app, redirect, render_template, request, session

bp = Blueprint('p02', __name__)


def database():
    db = sqlite3.connect(':memory:')
    db.executescript("""
        CREATE TABLE utenti (id INTEGER PRIMARY KEY, nome TEXT, email TEXT, password TEXT, ruolo TEXT);
        INSERT INTO utenti VALUES
            (1, 'Giulia', 'giulia@acme.example.it', 'k9-Betulla-tramonto', 'amministratore'),
            (2, 'Mario', 'mario@example.it', 'Lanterna-44-verde', 'cliente');
    """)
    return db


@bp.route('/accedi', methods=['GET', 'POST'])
def accedi():
    errore = None
    if request.method == 'POST':
        email, password = request.form.get('email', ''), request.form.get('password', '')
        # VULNERABILE: quello che scrive l'utente diventa parte della query.
        query = f"SELECT nome, ruolo FROM utenti WHERE email = '{email}' AND password = '{password}'"
        try:
            utente = database().execute(query).fetchone()
        except sqlite3.Error as e:
            errore = f'Errore del database: {e}'
        else:
            if utente:
                session['nome'], session['ruolo'] = utente
                return redirect('/pannello')
            errore = 'Email o password sbagliate.'
    return render_template('p02.html', titolo='Area riservata', errore=errore)


@bp.get('/pannello')
def pannello():
    if 'nome' not in session:
        return redirect('/accedi')
    flag = current_app.config['FLAG'] if session['ruolo'] == 'amministratore' else None
    return render_template('p02_pannello.html', titolo='Pannello degli ordini', nome=session['nome'], ruolo=session['ruolo'], flag=flag)
