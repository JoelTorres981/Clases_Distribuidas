#imagen del proyecto
# Especifica la imagen y la version
FROM python:latest

# Copia archivo al contenedor
# archivo y ruta (en este caso al contenedor pero puede ser ejem: ./bin)
COPY calculadora.py .

# Para ejecucion de comandos
RUN pip install flask
RUN pip install requests

# Puerto del contenedor
# EXPOSE y puerto
EXPOSE 5000

# Ejecutar
CMD ["python", "calculadora.py"]
