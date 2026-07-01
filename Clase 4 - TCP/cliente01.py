import socket

# Establecer IPv4 y TCP
cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Establecer ip y puerto
cliente.connect(("172.31.115.152", 5000))

while True:
    # Enviar
    msg = input("Ingrese un mensaje: ")
    cliente.send(msg.encode())

    if msg == "salir":
        break

    # Recibir
    respuesta = cliente.recv(1024)
    print("El servidor dice: ", respuesta.decode())

#cerrar
cliente.close()