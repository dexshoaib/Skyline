web: python manage.py collectstatic --noinput && python manage.py migrate && gunicorn skylinemain.wsgi:application --bind 0.0.0.0:$PORT
