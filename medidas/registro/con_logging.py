import logging, sys
registro = logging.Logger("convocatoria", "INFO")
registro.addHandler(logging.StreamHandler(sys.stdout))
registro.info("convocatoria leída con %d másteres", 9)
registro.info("consulta con nota %s: %d másteres", "7.061", 9)
