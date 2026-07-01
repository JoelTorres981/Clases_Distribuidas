# Especifica la imagen y la version
FROM python:latest

# Copia archivo al contenedor
COPY . .

# Para ejecucion de comandos
RUN pip install flask
RUN pip install mysql-connector-python

# Puerto del contenedor
EXPOSE 5000

# Ejecutar
CMD ["python", "app2.py"]
