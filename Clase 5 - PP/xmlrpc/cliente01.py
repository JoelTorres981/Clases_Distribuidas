# Se importa la herramienta para cliente
import xmlrpc.client

# Se crea la conexion con el servidor
# Se establece con la direccion del servidor
cliente=xmlrpc.client.ServerProxy("http://localhost:8000/")

# Se puede importar las funciones definidas por el servidor
r = cliente.sumar(3, 5)
print(f"La suma es: {r}")
r = cliente.restar(5, 3)
print(f"La resta es: {r}")
r = cliente.multiplicar(5, 3)
print(f"La multiplicacion es: {r}")
r = cliente.dividir(5, 3)
print(f"La divicion es: {r}")

