# Se importa la herramienta para crear el servidor
from xmlrpc.server import SimpleXMLRPCServer

# Se definen las funciones
def sumar(a, b):
    return a+b

def restar(a, b):
    return a-b

def multiplicar(a, b):
    return a*b

def dividir(a, b):
    return a/b

# Se crea el servidor para comunicarse con procesos remotos
# Con la direccion y el puerto
servidor = SimpleXMLRPCServer(("0.0.0.0", 8000))

# Registrar las funciones en el directorio para que el cliente pueda llamarlo
# Lo ideal es que se llame igual que la funcion (funcionSumar, "nombre para ser llamado por el cliente")
servidor.register_function(sumar, "sumar")
servidor.register_function(restar, "restar")
servidor.register_function(multiplicar, "multiplicar")
servidor.register_function(dividir, "dividir")

# Se inicia y se mantiene el servidor activo para recibir peticiones
# No es necesario poner bucle
servidor.serve_forever()