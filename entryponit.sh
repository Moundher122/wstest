#!/bin/bash
set -e
echo "Running migrations..."
python manage.py makemigrations chat
python manage.py migrate chat
exec daphne -b 0.0.0.0 -p 8000 wsproject.asgi:application
