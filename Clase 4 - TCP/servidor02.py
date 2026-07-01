import socket
import threading

# diccionario
usuarios = []

def manejoClientes(conn):
    while True:
        # Recibir
        msg = conn.recv(1024)
        print("El cliente dice: ", msg.decode())
        partes = msg.decode().split(",")
        
        if partes[0] == "1":    
            usuario = {
                "nombre": partes[1],
                "cedula": partes[2],
                "correo": partes[3],
                "telefono": partes[4]
            }
            usuarios.append(usuario)

            # Enviar 
            respuesta = "Cliente registrado"
            conn.send(respuesta.encode())
        if partes[0] == "2":
            cedula = partes[1]
            print(cedula)
            respuesta=""

            for i in usuarios:
                if cedula == i["cedula"]:
                    print(i["cedula"])
                    # Enviar 
                    respuesta = "Cliente encontrado"
                    conn.send(respuesta.encode())
                    break
                else:
                    # Enviar 
                    respuesta = "Cliente no encontrado"
                    conn.send(respuesta.encode())
                    break
        if partes[0] == "3":
            break
    conn.close()

servidor_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
servidor_socket.bind(("localhost", 5000))
servidor_socket.listen()
print("El servidor esperando confirmacion")

while True: 
    conn, adr = servidor_socket.accept()
    hilo = threading.Thread(target=manejoClientes, args=(conn,))
    hilo.start()

conn.close()
servidor_socket.close()