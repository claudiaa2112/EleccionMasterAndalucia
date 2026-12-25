import tinystructlog
registro = tinystructlog.get_logger("convocatoria")
registro.setLevel("INFO")
registro.info("convocatoria leída con %d másteres", 9)
registro.info("consulta con nota %s: %d másteres", "7.061", 9)
