import socket

# Crear Socket 
# socket.AF_INET -> IPv4
# socket.SOCK_DGRAM -> Especificando datagrama
cliente_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

# Direccion del servidor
ubiServidor=("172.31.115.152",5000)

# El cliente primero envia el mensaje
# Envio mensaje
mensaje = "Hola, soy el cliente"
cliente_socket.sendto(mensaje.encode(),ubiServidor)

# Recibir el mensaje
data, addr = cliente_socket.recvfrom(1024)

# Mensaje convertido a texto -> decode()
mensaje = data.decode()

# Imprimir el mensaje
print("El mensaje es: ", mensaje)

# Se cierra el socket del cliente
cliente_socket.close()
