import sys, structlog
registro = structlog.wrap_logger(structlog.PrintLogger(sys.stdout), wrapper_class=structlog.make_filtering_bound_logger("INFO"))
registro.info("convocatoria leída con %d másteres", 9)
registro.info("consulta con nota %s: %d másteres", "7.061", 9)
