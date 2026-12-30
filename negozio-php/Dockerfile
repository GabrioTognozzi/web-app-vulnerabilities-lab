FROM php:8.4-cli-alpine@sha256:c9d55046ede7de592a7af08e95bad3d634c9872042ecc4dfc6c86309dc7a3f0e
WORKDIR /srv
COPY avvia.sh /avvia.sh
COPY negozio.php pagina.php ./
RUN mkdir pubblica \
 && ln -s /run/lab/uploads pubblica/uploads \
 && ln -s /run/lab/flag.txt /flag.txt \
 && adduser -D -H -u 10001 negozio
USER negozio
CMD ["sh", "/avvia.sh"]
