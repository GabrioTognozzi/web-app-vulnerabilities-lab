"""Cross-Site Request Forgery: il cambio dell'email, e il sito dell'attaccante sulla porta 8081."""

from flask import Blueprint, Flask, Response, current_app, redirect, render_template, request, session
from waitress import serve

bp = Blueprint('p14', __name__)


@bp.route('/email', methods=['GET', 'POST'])
def email():
    if request.method == 'POST':
        session['email'] = 'mario@example.it'
        session['da_fuori'] = False
        return redirect('/email')
    flag = current_app.config['FLAG'] if session.get('da_fuori') else None
    return render_template('p14.html', titolo='La tua email', email=session.get('email'), flag=flag)


@bp.post('/email/cambia')
def cambia():
    if 'email' not in session:
        return render_template('errore.html', titolo='Prima devi accedere', testo='Per cambiare l’email serve una sessione aperta.'), 401
    # VULNERABILE: basta il cookie di sessione, che il browser allega da solo. Non c'è un token anti CSRF.
    session['email'] = request.form.get('email', '')[:80]
    # Solo per il laboratorio: l'Origin dice se la richiesta è partita da un'altra pagina.
    origine = request.headers.get('Origin', '')
    session['da_fuori'] = origine.split('://')[-1] != request.host
    return redirect('/email')


PRIMA_PAGINA = '<h1>Hai vinto un buono da 50 euro!</h1>\n<p>Grazie per aver partecipato.</p>\n'


def accanto(_flag):
    """Il sito dell'attaccante: una pagina sola, quella che lo studente scrive."""
    sito = Flask('attaccante', template_folder='/app/templates')
    stato = {'pagina': PRIMA_PAGINA}

    @sito.route('/', methods=['GET', 'POST'])
    def scrivi():
        if request.method == 'POST':
            stato['pagina'] = request.form.get('pagina', '')[:20000].replace('\r\n', '\n')
            return redirect('/?salvata=1')
        return render_template('p14_attaccante.html', pagina=stato['pagina'], salvata='salvata' in request.args)

    @sito.get('/premio')
    def premio():
        return Response('<!doctype html><meta charset="utf-8"><title>Il tuo premio</title>\n' + stato['pagina'], mimetype='text/html')

    serve(sito, host='0.0.0.0', port=8001, threads=4)
