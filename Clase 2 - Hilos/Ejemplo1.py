import threading
import time

def tarea():
    print("Hilo secundario")
    time.sleep(3)
    print("Fin hilo")

print("Hilo principal")
hilo = threading.Thread(target=tarea)
hilo.start()

