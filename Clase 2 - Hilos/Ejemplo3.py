import threading

def tarea(nombre):
    print("Hola",nombre)

hilo = threading.Thread(target=tarea,args=("Joel",))

hilo.start()
