"""Cross-Site Scripting reflected: la ricerca del negozio."""

from flask import Blueprint, current_app, render_template, request
from markupsafe import Markup

from .prodotti import PRODOTTI

bp = Blueprint('p03', __name__)


@bp.get('/cerca')
def cerca():
    q = request.args.get('q', '')
    trovati = [p for p in PRODOTTI if q.lower() in p['nome'].lower()] if q else []
    # VULNERABILE: Markup dice al template che il testo è già sicuro, e quindi non lo codifica.
    return render_template('p03.html', titolo='Cerca nel negozio', q=Markup(q), trovati=trovati)


@bp.post('/cerca/popup')
def popup():
    """La chiama la pagina quando parte un alert: è il modo in cui il laboratorio se ne accorge."""
    return current_app.config['FLAG']
