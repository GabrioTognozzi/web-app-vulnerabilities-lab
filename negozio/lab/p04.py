"""Template injection: il saluto personalizzato dell'email di conferma."""

from flask import Blueprint, render_template, render_template_string, request

bp = Blueprint('p04', __name__)


@bp.route('/saluto', methods=['GET', 'POST'])
def saluto():
    testo = request.form.get('saluto', 'Ciao Mario')
    try:
        # VULNERABILE: il testo dell'utente finisce dentro il template, non fra i suoi dati.
        anteprima = render_template_string(testo + ', grazie per il tuo ordine.')
    except Exception as e:
        anteprima = f'Errore nel template: {e}'
    return render_template('p04.html', titolo='Il saluto della conferma', testo=testo, anteprima=anteprima)
