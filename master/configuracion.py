import logging
import os
import sys

from kazoo.client import KazooClient
from kazoo.exceptions import NoNodeError
from kazoo.handlers.threading import KazooTimeoutError

NIVEL_REGISTRO = "ELECCION_MASTER_NIVEL_REGISTRO"
SERVIDOR = "ELECCION_MASTER_ZOOKEEPER"
NIVEL_POR_DEFECTO = "INFO"
ESPERA_MAXIMA = 1


def nivel_registro() -> str:
    direccion = os.environ.get(SERVIDOR)
    if direccion:
        zookeeper = KazooClient(hosts=direccion, timeout=ESPERA_MAXIMA)
        try:
            zookeeper.start(timeout=ESPERA_MAXIMA)
            return zookeeper.get(f"/{NIVEL_REGISTRO}")[0].decode()
        except (KazooTimeoutError, NoNodeError):
            pass
        finally:
            zookeeper.stop()
            zookeeper.close()
    return os.environ.get(NIVEL_REGISTRO, NIVEL_POR_DEFECTO)


def registro() -> logging.Logger:
    nuevo = logging.Logger("convocatoria", nivel_registro())
    nuevo.addHandler(logging.StreamHandler(sys.stdout))
    return nuevo
