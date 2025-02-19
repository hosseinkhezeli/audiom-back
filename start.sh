python3 manage.py migrate;
# python3 manage.py createsuperuser --noinput
python3 manage.py collectstatic --noinput
gunicorn audiom_core.asgi -k 'uvicorn.workers.UvicornWorker' -w 4
