import socket
import threading

servidor_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
servidor_socket.bind(("172.31.115.151", 5002))

print("Servidor Iniciado")

DATOS = [
    {"p": "Cedula", "r":""},
    {"p": "Nombre", "r":""},
    {"p": "Correo", "r":""},
    {"p": "Telefono", "r":""},
    {"p": "Preferencial (si/no)", "r":""},
    {"p": "Respuesta Servidor", "r":""},
    {"S": "Saldo", "D":""}
]

datos_cliente = []

def menu(data, addr, sock):

    sock.sendto(f"--- MENU ---\n1. Registrar usuario\n2. Consultar usuario\n3. Salir\nSeleccione una opcion: ".encode(),addr)
    mensaje = data.decode().strip().lower()
    print(mensaje)

    if mensaje == "1":
        datos = DATOS[0]["p"]
        sock.sendto(f"{datos}".encode(), addr)
        datos_cliente.append(mensaje)
        datos = DATOS[1]["p"]
        sock.sendto(f"{datos}".encode(), addr)
        datos_cliente.append(mensaje)
        datos = DATOS[2]["p"]
        sock.sendto(f"{datos}".encode(), addr)
        datos_cliente.append(mensaje)
        datos = DATOS[3]["p"]
        sock.sendto(f"{datos}".encode(), addr)
        datos_cliente.append(mensaje)
        datos = DATOS[4]["p"]
        sock.sendto(f"{datos}".encode(), addr)
        datos_cliente.append(mensaje)
        datos = DATOS[5]["p"]
        sock.sendto(f"Usuario registrado".encode(), addr)

        print(datos_cliente)
    if mensaje == "2":
        dato = DATOS[0]["p"]
        sock.sendto(f"Cedula: {dato}".encode(), addr)

        mensaje = data.decode().strip().lower()

        if len(mensaje) == 10:
            print(DATOS)

        return
    if mensaje == "3":
        print("Desconectado",addr)
        sock.sendto(f"Saliendo del sistema".encode(),addr)


while True:    
    data, addr = servidor_socket.recvfrom(1024)
    hilo = threading.Thread(target=menu, args=(data, addr, servidor_socket))
    hilo.start()
