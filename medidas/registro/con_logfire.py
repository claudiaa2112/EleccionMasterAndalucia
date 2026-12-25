import sys, logfire
registro = logfire.configure(local=True, send_to_logfire=False, console=logfire.ConsoleOptions(min_log_level="info", output=sys.stdout))
registro.info("convocatoria leída con {masteres} másteres", masteres=9)
registro.info("consulta con nota {nota}: {masteres} másteres", nota="7.061", masteres=9)
