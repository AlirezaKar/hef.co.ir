#!/usr/bin/env bash
set -euo pipefail
export DJANGO_SECRET_KEY=readme-preview-local-only-django-key
export DJANGO_DEBUG=True
export DJANGO_ALLOWED_HOSTS=localhost,127.0.0.1
export HISTORY_ROOT="$RUNNER_TEMP/hef-history"
python -m pip install -r backend/requirements.txt
cd backend
python manage.py migrate --noinput
python manage.py shell < ../.github/readme-capture/seed.py
python manage.py runserver 127.0.0.1:8000 --noreload >"$RUNNER_TEMP/preview-hef.log" 2>&1 &
curl -fsS --retry 30 --retry-all-errors --retry-delay 1 http://127.0.0.1:8000/ >/dev/null
