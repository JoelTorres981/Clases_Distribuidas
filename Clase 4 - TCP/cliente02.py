import socket

cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
cliente.connect(("localhost", 5000))

def menu():
    print("--- MENU ---\n1. Registrar\n2. Buscar\n3. Salir")
    opcion = input("Seleccione una opcion: ")
    if opcion == "1":
        registrar(opcion)
    elif opcion == "2":
        buscar(opcion)
    elif opcion == "3":
        salir(opcion)
    else:
        print("Opcion invalida")
        menu()

def salir(opcion):
    msg = opcion
    cliente.send(msg.encode())
    cliente.close()

def registrar(opcion):
    # Enviar
    nombre = input("Ingrese el nombre: ")
    cedula = input("Ingrese la cedula: ")
    correo = input("Ingrese el correo: ")
    telefono = input("Ingrese el telefono: ")
    msg = opcion +","+ nombre +","+ cedula +","+ correo +","+ telefono
    cliente.send(msg.encode())

    # Recibir
    respuesta = cliente.recv(1024)
    print("El servidor dice: ", respuesta.decode())
    menu()

def buscar(opcion):
    # Enviar
    cedula = input("Ingrese la cedula: ")
    respuesta = opcion +","+ cedula
    cliente.send(respuesta.encode())

    # Recibir
    respuesta = cliente.recv(1024)
    print("El servidor dice: ", respuesta.decode())

    if respuesta.decode() == "Cliente encontrado":
        menu2()
    else: 
        menu()

    menu()

def recargar():
    # enviar
    cedula = input("Ingrese la cedula")
    saldo = input("Ingrese el valor")
    msg = "4" +","+ cedula +","+ saldo
    
    cliente.send(msg.encode())

    # recibir
    msg = cliente.recv(1024)
    print("El servidor dice: ", msg.decode())
    menu()

def menu2():
    print("--- MENU 2---\n1. Recargar\n2. Salir")
    opcion = input("Seleccione una opcion: ")
    if opcion == "1":
        recargar(opcion)
    elif opcion == "2":
        salir(opcion)
    else:
        print("Opcion invalida")
        menu()


menu()

#cerrar
cliente.close()