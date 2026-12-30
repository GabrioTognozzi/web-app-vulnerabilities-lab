"""Path traversal: le foto dei prodotti."""

import mimetypes

from flask import Blueprint, Response, render_template, request

bp = Blueprint('p06', __name__)

CARTELLA = '/app/static/img'


@bp.get('/immagine')
def immagine():
    # VULNERABILE: il nome arriva dall'utente e nessuno controlla dove porta il percorso.
    percorso = CARTELLA + '/' + request.args.get('file', '')
    try:
        with open(percorso, 'rb') as f:
            contenuto = f.read(5_000_000)
    except (OSError, ValueError) as e:
        motivo = getattr(e, 'strerror', None) or str(e)
        return render_template('p06.html', titolo='Immagine non disponibile', percorso=percorso, motivo=motivo), 404
    tipo = mimetypes.guess_type(percorso)[0] or ''
    return Response(contenuto, mimetype=tipo if tipo.startswith('image/') else 'text/plain')
