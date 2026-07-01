#imagen del proyecto
# Especifica la imagen y la version
FROM python:latest

# Copia archivo al contenedor
# archivo y ruta (en este caso al contenedor pero puede ser ejem: ./bin)
COPY resta.py .

# Para ejecucion de comandos
RUN pip install flask

# Puerto del contenedor
# EXPOSE y puerto
EXPOSE 5002

# Ejecutar
CMD ["python", "resta.py"]
