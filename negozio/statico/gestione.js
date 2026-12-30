// Gestionale ACME
const API = '/gestione/api';
const app = document.getElementById('gestionale');
const { id, ruolo } = app.dataset;

async function chiama(metodo, percorso, corpo) {
  const risposta = await fetch(API + percorso, {
    method: metodo,
    headers: { 'Content-Type': 'application/json' },
    body: corpo && JSON.stringify(corpo),
  });
  return risposta.json();
}

const elencaOrdini = () => chiama('GET', '/ordini');
const cancellaOrdine = (ordine) => chiama('DELETE', `/ordini/${ordine}`);
const cambiaRuolo = (utente, nuovoRuolo) => chiama('PUT', `/utenti/${utente}/ruolo`, { ruolo: nuovoRuolo });

function cella(testo) {
  const td = document.createElement('td');
  td.append(testo);
  return td;
}

async function mostra() {
  const righe = (await elencaOrdini()).map((o) => {
    const tr = document.createElement('tr');
    tr.append(cella(o.id), cella(o.cliente), cella(o.prodotto), cella(o.stato));
    // I comandi si vedono soltanto se l'utente è amministratore.
    if (ruolo === 'admin') {
      const bottone = document.createElement('button');
      bottone.textContent = 'Cancella';
      bottone.onclick = () => cancellaOrdine(o.id).then(mostra);
      tr.append(cella(bottone));
    }
    return tr;
  });
  document.getElementById('ordini').replaceChildren(...righe);
}

if (ruolo === 'admin') {
  const modulo = document.getElementById('ruoli');
  modulo.hidden = false;
  modulo.onsubmit = async (e) => {
    e.preventDefault();
    await cambiaRuolo(modulo.utente.value, modulo.ruolo.value);
    location.reload();
  };
}

mostra();
