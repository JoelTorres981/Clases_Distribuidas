import threading
import time

def tarea(archivo,peso):
    print("Descargando",archivo,peso)
    time.sleep(0.2)
    print("Descarga completa:",archivo)

h1 = threading.Thread(target=tarea, args=("archivo1.zip","(5 MB)"))
h2 = threading.Thread(target=tarea, args=("archivo2.mp4","(7 MB)"))
h3 = threading.Thread(target=tarea, args=("archivo3.pdf","(3 MB)"))

h1.start()
h2.start()
h3.start()
