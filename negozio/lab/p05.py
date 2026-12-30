"""Command injection: la pagina di diagnostica."""

import subprocess

from flask import Blueprint, render_template, request

bp = Blueprint('p05', __name__)


@bp.route('/diagnostica', methods=['GET', 'POST'])
def diagnostica():
    indirizzo = request.form.get('indirizzo', '')
    uscita = None
    if indirizzo:
        try:
            # VULNERABILE: con shell=True la riga intera la interpreta la shell.
            esito = subprocess.run(f'ping -c 1 -W 2 {indirizzo}', shell=True, capture_output=True, text=True, errors='replace', timeout=10)
            uscita = (esito.stdout + esito.stderr)[:20000] or '(nessuna risposta)'
        except subprocess.TimeoutExpired:
            uscita = 'Il comando ha impiegato più di 10 secondi ed è stato fermato.'
    return render_template('p05.html', titolo='Diagnostica', indirizzo=indirizzo, uscita=uscita)
