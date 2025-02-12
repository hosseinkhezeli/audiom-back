ARG CI_REGISTRY
FROM ${CI_REGISTRY}/python:3.12-slim
# RUN echo "for disable layer caching" ; \
#     apk update ; apk upgrade ; apk add ffmpeg libmagic file postgresql-client; rm -rf /var/cache/apk/*

RUN echo 'Acquire::http { Proxy "http://apt-cacher.mci.dev:27246/"; }' > /etc/apt/apt.conf.d/01apt-proxy.conf
RUN echo 'Acquire::https { Proxy "http://apt-cacher.mci.dev:27246/"; }' >> /etc/apt/apt.conf.d/01apt-proxy.conf

RUN apt-get update &&\
    DEBIAN_FRONTEND=noninteractive apt-get upgrade &&\ 
    DEBIAN_FRONTEND=noninteractive apt-get install -y ffmpeg libmagic-dev postgresql-client &&\
    apt-get clean &&\
    apt-get autoclean &&\
    apt-get remove &&\
    apt-get autoremove -y

COPY requirements.txt /app/requirements.txt
WORKDIR /app
ARG PIP_INDEX_URL
RUN pip3 install --upgrade pip
RUN pip3 install --index-url ${PIP_INDEX_URL} -r requirements.txt --no-cache-dir

COPY . .

RUN chmod +x start.sh


ENV DJANGO_SUPERUSER_USERNAME='admin'
ENV DJANGO_SUPERUSER_PASSWORD='audiom'
ENV DJANGO_SUPERUSER_EMAIL='admin@audiom.ir'

CMD ["sh", "start_audiom.sh"]
EXPOSE 8000
