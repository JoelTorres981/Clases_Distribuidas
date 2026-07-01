import threading
import time

contador=0

def incrementar(hilo):
    global contador
    for i in range(3):
        temp = contador
        print(hilo, "lee: " ,temp)
        time.sleep(0.2)
        temp += i
        contador = temp
        print(hilo, "escribe: ",contador)

h1=threading.Thread(target=incrementar,args=("Hilo A",))
h2=threading.Thread(target=incrementar,args=("Hilo B",))

h1.start()
h2.start()

h1.join()
h2.join()

print("Contador Final:",contador)
