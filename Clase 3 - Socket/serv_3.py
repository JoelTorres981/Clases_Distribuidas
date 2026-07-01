import socket
import threading

servidor_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
servidor_socket.bind(("172.31.115.151", 12345))

print("Servidor Iniciado")

PREGUNTAS = [
    {"p": "¿Cual es la capital de Ecuador?", "r": "quito"},
    {"p": "¿Cuanto es 5 + 7?", "r": "12"},
    {"p": "¿En que lenguaje estamos programando?", "r": "python"},
    {"p": "¿Cual es el puerto de este servidor?", "r": "5000"},
    {"p": "¿UDP es orientado a conexión? (si/no)", "r": "no"}
]

clientes_progreso = {}

def manejar_cliente(data, addr, sock):
    mensaje = data.decode().strip().lower()
    
    # Si el cliente no está en el diccionario, es un cliente nuevo
    if addr not in clientes_progreso:
        clientes_progreso[addr] = 0
        pregunta = PREGUNTAS[0]["p"]
        sock.sendto(f"Bienvenido {mensaje}. Pregunta 1: {pregunta}".encode(), addr)
        return

    idx = clientes_progreso[addr]
    respuesta_correcta = PREGUNTAS[idx]["r"]

    if mensaje == respuesta_correcta:
        feedback = "Correcto "
    else:
        feedback = f"Incorrecto (era {respuesta_correcta}). "

    # Avanzar a la siguiente pregunta
    idx += 1
    clientes_progreso[addr] = idx

    if idx < len(PREGUNTAS):
        sig_pregunta = PREGUNTAS[idx]["p"]
        msg = f"{feedback}Pregunta {idx+1}: {sig_pregunta}"
        sock.sendto(msg.encode(), addr)
    else:
        sock.sendto(f"{feedback}Has terminado las 5 preguntas".encode(), addr)
        del clientes_progreso[addr]

while True:
    data, addr = servidor_socket.recvfrom(1024)
    hilo = threading.Thread(target=manejar_cliente, args=(data, addr, servidor_socket))
    hilo.start()
