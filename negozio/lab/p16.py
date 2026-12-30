"""Security misconfiguration: il calcolo della spedizione, con la modalità di debug accesa."""

import platform
import traceback
from importlib.metadata import version

from flask import Blueprint, current_app, flash, redirect, render_template, request, session

bp = Blueprint('p16', __name__)

# VULNERABILE: impostazioni pensate per lo sviluppo, rimaste uguali in produzione.
IMPOSTAZIONI = {
    'DEBUG': True,
    'AMBIENTE': 'produzione',
    'STATO_URL': '/spedizione/stato',
    'STATO_UTENTE': 'admin',
    'STATO_PASSWORD': 'admin',
}


@bp.get('/spedizione')
def spedizione():
    peso = request.args.get('peso')
    costo = None
    if peso is not None:
        try:
            costo = calcola(peso)
        except Exception:
            if IMPOSTAZIONI['DEBUG']:
                # I framework coprono i valori che riconoscono come password, e mostrano tutto il resto.
                visibili = {k: '********' if 'PASSWORD' in k else v for k, v in IMPOSTAZIONI.items()}
                versioni = f"Python {platform.python_version()}, Flask {version('flask')}"
                return render_template('p16_debug.html', traccia=traceback.format_exc(), impostazioni=visibili, versioni=versioni), 500
            raise
    return render_template('p16.html', titolo='Quanto costa la spedizione', peso=peso, costo=costo)


def calcola(peso):
    chili = float(peso)
    return round(5 + 1.5 * chili, 2)


@bp.route('/spedizione/stato', methods=['GET', 'POST'])
def stato():
    if request.method == 'POST':
        if (request.form.get('utente'), request.form.get('password')) == (IMPOSTAZIONI['STATO_UTENTE'], IMPOSTAZIONI['STATO_PASSWORD']):
            session['stato'] = True
            return redirect('/spedizione/stato')
        flash('Utente o password sbagliati.')
    flag = current_app.config['FLAG'] if session.get('stato') else None
    return render_template('p16_stato.html', titolo='Stato del servizio', flag=flag)
