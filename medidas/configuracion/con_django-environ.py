import environ
print(environ.Env().str("ELECCION_MASTER_NIVEL_REGISTRO", default="INFO"))
