from kazoo.client import KazooClient
zookeeper = KazooClient(hosts="zookeeper:2181", timeout=1)
zookeeper.start(timeout=1)
print(zookeeper.get("/ELECCION_MASTER_NIVEL_REGISTRO")[0].decode())
zookeeper.stop()
zookeeper.close()
