python3 manage.py migrate;
# python3 manage.py createsuperuser --noinput
python3 manage.py collectstatic --noinput
gunicorn audiom_core.asgi --bind 0.0.0.0:8000 -k uvicorn.workers.UvicornWorker -w 4  --access-logfile gunicorn_access.log --access-logformat '%({origin}i)s'