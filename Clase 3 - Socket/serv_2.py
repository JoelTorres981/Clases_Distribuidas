import socket
import threading
# Servidor recibe el mensaje y cliente envia

# Crear Socket
# socket.AF_INET -> IPv4
# socket.SOCK_DGRAM -> Especificando datagrama
servidor_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

# Asignar IP y puerto
servidor_socket.bind(("172.31.115.151",5000))
print("Esperando conexiones... ")

# Hilo para manejo de los clientes
def manejo_cliente(data, addr, servidor_socket):
    # Mensaje viene en bytes y toca hacer conversion
    # Mensaje convertido a texto -> decode()
    mensaje = data.decode()

    # Imprimir el mensaje
    print("El mensaje es: ", mensaje)
    print("La direccion de origen es: ", addr)

    # Enviar un mensaje
    respuesta = input("Escribe la respuesta: ")
    # Mensaje convertido a byte -> encode()
    servidor_socket.sendto(respuesta.encode(), addr)

# Se hace un bucle para que no se cierre la conexion
# El servidor queda bloqueado hasta que reciba el mensaje
while True:
    # Devuelve el mensaje en bytes y la direccion que se esta comunicando
    # 1024 -> Es el tamaño del mensaje en bytes
    data, addr = servidor_socket.recvfrom(1024)
    hilo = threading.Thread(target=manejo_cliente,args=(data, addr, servidor_socket))
    hilo.start()
