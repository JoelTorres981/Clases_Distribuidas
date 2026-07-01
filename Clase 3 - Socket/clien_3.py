import socket

IP_SERV = "172.31.115.151"
PORT_SERV = 5000

cliente_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

# Mensaje inicial para empezar el juego
mensaje = input("Mensaje inicial: ")
cliente_socket.sendto(mensaje.encode(), (IP_SERV, PORT_SERV))

for i in range(5):
    # Recibe la pregunta o feedback
    data, addr = cliente_socket.recvfrom(1024)
    print(f"\nServidor: {data.decode()}")
    
    # Envía respuesta
    respuesta = input("Respuesta Cliente: ")
    cliente_socket.sendto(respuesta.encode(), (IP_SERV, PORT_SERV))

# Recibir mensaje final
final, addr = cliente_socket.recvfrom(1024)
print(f"\nServidor: {final.decode()}")

cliente_socket.close()