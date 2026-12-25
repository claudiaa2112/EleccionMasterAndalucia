#!/bin/sh
set -e

docker build -t medir-objetivo-7 .
docker network create medir7
docker run -d --rm --name zookeeper --network medir7 zookeeper
docker run -d --rm --name etcd --network medir7 gcr.io/etcd-development/etcd:v3.7.5 \
    etcd --listen-client-urls http://0.0.0.0:2379 --advertise-client-urls http://etcd:2379
sleep 8
docker exec zookeeper zkCli.sh -server localhost:2181 create /ELECCION_MASTER_NIVEL_REGISTRO DEBUG
docker exec etcd etcdctl put ELECCION_MASTER_NIVEL_REGISTRO DEBUG

medir() {
    docker run --rm --network medir7 -e ELECCION_MASTER_NIVEL_REGISTRO=DEBUG \
        -v "$PWD/medidas":/medidas:ro --entrypoint sh medir-objetivo-7 \
        -c "${2:+uv pip install -q --compile-bytecode --python /opt/entorno/bin/python $2 &&} /opt/entorno/bin/python /medidas/mide.py /medidas/$1"
}

medir registro/con_logging.py
medir registro/con_structlog.py structlog
medir registro/con_tinystructlog.py tinystructlog
medir registro/con_logfire.py logfire

medir configuracion/con_os.py
for biblioteca in python-decouple environs prettyconf django-environ everett; do
    medir configuracion/con_$biblioteca.py $biblioteca
done

medir servidor/con_kazoo.py kazoo
medir servidor/con_etcd3gw.py etcd3gw

docker stop zookeeper etcd
docker network rm medir7
