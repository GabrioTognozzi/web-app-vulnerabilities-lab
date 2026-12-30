"""Mette la flag al suo posto, poi accende il laboratorio indicato in LAB."""

import base64
import os
import pathlib
import secrets
import sys

RUN = pathlib.Path('/run/lab')
lab = os.environ['LAB']
flag = base64.b64decode(os.environ.pop('FLAG', '')).decode()

if lab in ('p05', 'p09'):
    (RUN / 'flag.txt').write_text(flag + '\n')
elif lab == 'p06':
    (RUN / 'segreti.env').write_text(f'NOME_APP=negozio\nCHIAVE_SPEDIZIONI={flag}\n')
elif lab == 'p18':
    # Il nome del file non si indovina: per leggerlo bisogna prima elencare la cartella.
    (RUN / 'flag').mkdir(exist_ok=True)
    (RUN / 'flag' / f'{secrets.token_hex(8)}.txt').write_text(flag + '\n')
    (RUN / 'redazione.env').write_text('REDAZIONE_UTENTE=redazione\nREDAZIONE_PASSWORD=Volantino-Primavera-26\n')
else:
    os.environ['LAB_FLAG'] = flag

# execve: la variabile FLAG sparisce anche da /proc, dove un path traversal la troverebbe.
os.execve(sys.executable, [sys.executable, 'app.py'], dict(os.environ))
