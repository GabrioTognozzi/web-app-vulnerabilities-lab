FROM python:3.13-slim-trixie@sha256:8ecf205d1da0963036b80808e1d91b2a92c6eb305ecf9e663b5b4934e33d0f1f

# ping serve alla pagina di diagnostica. Senza i suoi permessi speciali: ai container li togliamo tutti.
RUN apt-get update \
 && apt-get install -y --no-install-recommends iputils-ping libcap2-bin \
 && (setcap -r "$(command -v ping)" || true) \
 && apt-get purge -y --auto-remove libcap2-bin \
 && rm -rf /var/lib/apt/lists/*

COPY requirements.txt /tmp/requirements.txt
RUN pip install --no-cache-dir --disable-pip-version-check -r /tmp/requirements.txt

WORKDIR /app
COPY avvia.py app.py ./
COPY lab lab
COPY templates templates
COPY statico static
COPY documenti documenti

# Le flag nascono all'accensione in /run/lab, l'unica cartella scrivibile: qui ci sono solo i nomi.
RUN mkdir config \
 && ln -s /run/lab/segreti.env config/segreti.env \
 && ln -s /run/lab/redazione.env config/redazione.env \
 && ln -s /run/lab/flag.txt /flag.txt \
 && ln -s /run/lab/flag /flag \
 && useradd --uid 10001 --no-create-home --shell /usr/sbin/nologin negozio

ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
USER negozio
CMD ["python", "avvia.py"]
