# Importar libreria
import socket
import threading

def manejoClientes(conn):
    while True:
        # Se recibe los datos del cliente
        # msg -> mensaje
        # recv() -> recibe mensajes en bytes
        # 1024 -> tamaño maximo de bytes a recibir
        msg = conn.recv(1024)
        print("El mensaje dice: ", msg.decode())

        if msg.decode() == "salir":
            print("Cliente desconectado")
            break

        # enviar mensaje
        # respuesta.encode() -> manda en bytes la respuesta
        respuesta = "Hola, soy el servidor"
        conn.send(respuesta.encode())
    conn.close()

# Establecer conexion con IPv4 y con TCP
servidor_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Asociar el socket a una IP y puerto
# localhost -> Solo para la misma maquina
# 0.0.0.0 -> Para cualquier maquina de la red
servidor_socket.bind(("172.31.115.151", 5000))

# El servidor esta listo para recibir peticiones de los clientes
# Se puede limitar poniendo un numero por ejemplo   
# listen(5) -> numero maximo de conexiones en la cola
servidor_socket.listen()
print("El servidor esperando confirmacion")

while True: 
    # Se acepta una conexion entrante
    # conn -> conexion -> nuevo socket para comunicarse con el cliente
    # adr -> direccion -> IP y puerto del cliente
    conn, adr = servidor_socket.accept()

    # Hilo
    hilo = threading.Thread(target=manejoClientes, args=(conn,))
    hilo.start()

conn.close()
servidor_socket.close()