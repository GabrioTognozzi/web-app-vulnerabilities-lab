"""La vetrina: i prodotti e l'elenco dei laboratori. Qui non c'è niente da attaccare."""

import base64

from flask import Blueprint, make_response, redirect, render_template, request

from .prodotti import PRODOTTI

bp = Blueprint('vetrina', __name__)

LABORATORI = [
    ('SQL injection', '/accedi'),
    ('Cross-Site Scripting', '/cerca'),
    ('Template injection', '/saluto'),
    ('Command injection', '/diagnostica'),
    ('Path traversal', '/immagine?file=scarpe.jpg'),
    ('Server-Side Request Forgery', '/importa'),
    ('File upload', '/profilo'),
    ('XML External Entity', '/api/ordini'),
    ('Insecure deserialization', '/admin'),
    ('Autorizzazione debole', '/gestione'),
    ('IDOR', '/fatture'),
    ('Mass assignment', '/account'),
    ('Cross-Site Request Forgery', '/email'),
    ('Broken business logic', '/carrello'),
    ('Security misconfiguration', '/spedizione'),
    ('Segreti esposti e componenti con CVE note', '/magazzino'),
    ('Remote Code Execution e catene', '/assistenza'),
]

# Il visitatore, come oggetto PHP: lo rilegge /admin nel laboratorio di insecure deserialization.
OSPITE = 'O:7:"Profilo":2:{s:4:"nome";s:6:"ospite";s:5:"ruolo";s:6:"utente";}'


@bp.get('/')
def ingresso():
    # Si comincia dal primo laboratorio. Il cookie nasce già qui, perché la scheda di P-10 dice di aprire il negozio.
    return con_profilo(redirect('/accedi'))


@bp.get('/negozio')
def home():
    return con_profilo(make_response(render_template('home.html', titolo='Il negozio', prodotti=PRODOTTI, laboratori=LABORATORI)))


def con_profilo(risposta):
    if 'profilo' not in request.cookies:
        risposta.set_cookie('profilo', base64.b64encode(OSPITE.encode()).decode())
    return risposta
