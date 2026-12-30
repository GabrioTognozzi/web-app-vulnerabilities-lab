"""XML External Entity: gli ordini dei fornitori."""

from flask import Blueprint, Response, render_template, request
from lxml import etree

bp = Blueprint('p09', __name__)


@bp.get('/api/ordini')
def istruzioni():
    return render_template('p09.html', titolo='API per i fornitori')


@bp.post('/api/ordini')
def ordine():
    # VULNERABILE: il parser risolve le entità esterne dichiarate nel documento.
    parser = etree.XMLParser(resolve_entities=True, load_dtd=True, no_network=True)
    try:
        documento = etree.fromstring(request.get_data(), parser)
    except etree.XMLSyntaxError as e:
        return Response(f'XML non valido: {e}\n', status=400, mimetype='text/plain')
    prodotto = documento.find('prodotto')
    if prodotto is None:
        return Response('Nell’ordine manca il prodotto.\n', status=400, mimetype='text/plain')
    nome = ''.join(prodotto.itertext()).strip()
    return Response(f'Ordine ricevuto per {nome}\n', mimetype='text/plain')
