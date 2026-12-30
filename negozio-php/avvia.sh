#!/bin/sh
# Mette la flag al suo posto, poi accende il laboratorio indicato in LAB.
set -e
mkdir -p /run/lab/uploads
[ "$LAB" = p08 ] && printf '%s' "$FLAG" | base64 -d > /run/lab/flag.txt
[ "$LAB" = p10 ] && printf '%s' "$FLAG" | base64 -d > /run/lab/admin.txt
unset FLAG
export PHP_CLI_SERVER_WORKERS=4
# Le cartelle caricate si servono così come sono, PHP compreso; tutto il resto passa da negozio.php.
exec php -d display_errors=0 -d upload_max_filesize=4M -d post_max_size=5M -S 0.0.0.0:8000 -t /srv/pubblica /srv/negozio.php
