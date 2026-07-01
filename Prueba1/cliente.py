import socket

cliente_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
direccionServidor = ("172.31.115.151",5001)

# Mensaje inicial para empezar
mensaje = input("Ingresa tu nombre: ")
cliente_socket.sendto(mensaje.encode(), direccionServidor)

while True:
    # Recibe el menu
    data, addr = cliente_socket.recvfrom(1024)
    respuesta = input(data.decode())

    # Opciones menú
    if(respuesta == 1):
        for i in range(6):
            # Recibe el campo a llenar
            data, addr = cliente_socket.recvfrom(1024)
            # Envía respuesta
            respuesta = input(data.decode())
            cliente_socket.sendto(respuesta.encode(), direccionServidor)
    elif(respuesta ==2 ): # Búsqueda de usuario
        # Recibe el campo a llenar, cédula
        data, addr = cliente_socket.recvfrom(1024)
        # Envía respuesta
        respuesta = input(data.decode())
        cliente_socket.sendto(respuesta.encode(), direccionServidor)

        #Recibe respuesta servidor
        data, addr = cliente_socket.recvfrom(1024)
        mensaje = data.decode()
        print(mensaje)

    if (mensaje == "usuario encontrado"):
        # Recibe el menu para recargar tarjeta o regresar
        data, addr = cliente_socket.recvfrom(1024)
        respuesta = input(data.decode())

    elif (respuesta == 3):
        # Recibir el mensaje en bytes
        data, direccionO = cliente_socket.recvfrom(1024)
        cliente_socket.close()
        break