#!/usr/bin/env bash

set -e

python /opt/app/wait_for_db.py
python /opt/app/manage.py migrate --noinput
python /opt/app/manage.py collectstatic --noinput

exec uwsgi --strict --ini /opt/app/uwsgi.ini
