import threading
import time

contador=0
lock=threading.Lock()

def incrementar(hilo):
    global contador
    for i in range(3):
        with lock:
            temp = contador
            print(hilo, "lee: " ,temp)
            time.sleep(0.2)
            temp += i
            contador = temp
            print(hilo, "escribe: ",contador)

h1=threading.Thread(target=incrementar,args=("Hilo A",))
h2=threading.Thread(target=incrementar,args=("Hilo B",))
h3=threading.Thread(target=incrementar,args=("Hilo C",))

h1.start()
h2.start()
h3.start()

h1.join()
h2.join()
h3.join()

print("Contador Final:",contador)
