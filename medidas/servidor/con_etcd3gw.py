import etcd3gw
print(etcd3gw.client(host="etcd", port=2379, timeout=1).get("ELECCION_MASTER_NIVEL_REGISTRO")[0].decode())
