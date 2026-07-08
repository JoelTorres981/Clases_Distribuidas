# Dockerfile
FROM python:3.11

# Copiar los scripts del MapReduce al contenedor
COPY mapReduce.py /app/mapReduce.py

# Establecer el directorio de trabajo
WORKDIR /app

# Instala las dependencias necesarias
RUN pip install mrjob