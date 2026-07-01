import threading
import time

def tarea(turno, cliente):
    print("Turno",turno,"asignado")
    time.sleep(0.2)
    print("Cliente",cliente,": Recibi el turno",turno)

for i in range(1,4):
    h = threading.Thread(target=tarea, args=(i,i))
    h.start()

