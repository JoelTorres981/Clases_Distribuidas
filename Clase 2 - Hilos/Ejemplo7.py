import threading
import time

def tarea(cliente):
        print("Atendiendo al cliente",cliente)
        time.sleep(0.2)
        print("Cliente",cliente,"atendido")

h1 = threading.Thread(target=tarea, args=(1,))
h1.start()
h2 = threading.Thread(target=tarea, args=(2,))
h2.start()
h3 = threading.Thread(target=tarea, args=(3,))
h3.start()
h4 = threading.Thread(target=tarea, args=(4,))
h4.start()

h1.join()
h2.join()
h3.join()
h4.join()

print("Fin")