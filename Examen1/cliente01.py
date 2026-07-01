# Se importa la herramienta para cliente
import xmlrpc.client

# Se crea la conexion con el servidor
# Se establece con la direccion del servidor
cliente=xmlrpc.client.ServerProxy("http://servidor:8000/", allow_none=True)
contador = 1

def menu():
    print("MENU")
    print("1. Listar peliculas")
    print("2. Crear peliculas")
    print("3. Actualizar peliculas")
    print("4. Eliminar peliculas")
    print("5. Salir")
    opcion=input("Ingrese una opcion: ")
    if opcion == "1":
        listar()
        menu()
    elif opcion == "2":
        crear()
        menu()
    elif opcion == "3":
        actualizar()
        menu()
    elif opcion == "4":
        eliminar()
        menu()
    elif opcion == "5":
        return
    else:
        print("Opcion incorrecta")
        menu()

def crear():
    i = contador
    a = input("Ingrese el nombre: ")
    b = input("Ingrese el genero: ")
    cliente.crear(i, a, b)
    print("Pelicula registrada")
    contador = contador + 1

def listar():
    r = cliente.listar()
    print(r)
    
def actualizar():
    i = input("ID: ")
    a = input("Ingrese el nombre: ")
    b = input("Ingrese el genero: ")
    cliente.actualizar(i, a, b)
    print("Pelicula actualizada")

def eliminar():
    a = input("ID: ")
    cliente.eliminar(a)
    print("Pelicula eliminada")

menu()