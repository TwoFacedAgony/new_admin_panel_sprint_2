FROM python:3.10.16

WORKDIR /opt/app

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
ENV UWSGI_PROCESSES=1
ENV UWSGI_THREADS=16
ENV UWSGI_HARAKIRI=240
ENV DJANGO_SETTINGS_MODULE=example.settings

COPY requirements.txt requirements.txt

RUN pip install --upgrade pip \
    && pip install -r requirements.txt

COPY uwsgi/uwsgi.ini uwsgi.ini
COPY wait_for_db.py wait_for_db.py
COPY run_uwsgi.sh run_uwsgi.sh
COPY . .

RUN mkdir -p /opt/app/static /opt/app/media \
    && chmod +x /opt/app/run_uwsgi.sh

EXPOSE 8000

ENTRYPOINT ["/opt/app/run_uwsgi.sh"]
