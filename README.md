# Il laboratorio di «Web App Vulnerabilities»

È il negozio online di ACME, un'azienda che non esiste. È vulnerabile apposta: ogni pagina ha la
vulnerabilità di una lezione. Gli scenari, gli indizi e le soluzioni sono sul sito del corso,
https://courses.cyberleap.it.

## Che cosa ti serve

- Docker, con almeno 2 GB di memoria e 2 GB di disco liberi. Su Windows e Mac installa Docker Desktop
  e tienilo aperto. Su Linux va bene Docker Engine con il plugin Compose.
- Un browser.

## Come si usa

Apri un terminale, scarica il laboratorio e accendilo:

    git clone https://github.com/GabrioTognozzi/web-app-vulnerabilities-lab.git
    cd web-app-vulnerabilities-lab
    docker compose up

Non hai Git? Qui su GitHub premi **Code**, poi **Download ZIP**. Decomprimi il file, apri un terminale
nella cartella e lancia solo `docker compose up`.

La prima volta scarica quello che serve e ci mette qualche minuto. Quando nel terminale le righe si
fermano, apri http://localhost:8080: si parte dalla pagina di accesso, che è il primo laboratorio. Gli
altri sono nell'elenco «Tutti i laboratori», in fondo a ogni pagina.

Per spegnerlo premi Ctrl+C, poi:

    docker compose down

Si cancella anche tutto quello che hai cambiato: la volta dopo riparti da capo.

Per prendere le novità, `git pull` e poi di nuovo `docker compose up`.

## Se qualcosa non va

- **«Cannot connect to the Docker daemon»**: Docker non è acceso. Apri Docker Desktop e riprova.
- **«port is already allocated»**: un altro programma usa la porta 8080 oppure la 8081. Chiudilo e riprova.
- **Un laboratorio si è bloccato**: `docker compose restart p05`, con il numero della lezione.
- **Vuoi togliere tutto dal computer**: `docker compose down --rmi all`.

## Sicurezza

Il negozio risponde solo dal tuo computer, e i suoi container non escono su Internet e non vedono i
tuoi file. Resta un'applicazione che si fa attaccare: accendila quando ti serve, e non cambiare gli
indirizzi in `compose.yaml` per aprirla ad altri.

Quello che impari qui provalo solo su sistemi tuoi, oppure su sistemi per cui hai un'autorizzazione.

## Uso

© Cyberleap. Puoi scaricare il laboratorio, usarlo e modificarlo per studiare. Non puoi rivenderlo né
pubblicarlo come tuo.
