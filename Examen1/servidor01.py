# Se importa la herramienta para crear el servidor
from xmlrpc.server import SimpleXMLRPCServer

peliculas = []

def crear(i, a, b):
    pelicula = {
        "id":i,
        "nombre": a,
        "genero": b
    }
    peliculas.append(pelicula)

def listar():
    return peliculas

def eliminar(a):
    for i in peliculas:
        if a == i["id"]:
            peliculas.remove(i)

def actualizar(i, a, b):
    for j in peliculas:
        if i == j["id"]:
            peliculas.remove(j)
            pelicula = {
                "id":i,
                "nombre": a,
                "genero": b
            }
            peliculas.append(pelicula)

servidor = SimpleXMLRPCServer(("0.0.0.0", 8000), allow_none=True)
servidor.register_function(crear, "crear")
servidor.register_function(listar, "listar")
servidor.register_function(eliminar, "eliminar")
servidor.register_function(actualizar, "actualizar")

servidor.serve_forever()