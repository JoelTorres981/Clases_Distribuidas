import threading

def imprimir(hilo):
    print("Hilo",hilo,"esta imprimendo su conjunto de numeros:")
    for i in range(5):
        print("Hilo", hilo,"numero: ",i)
    print("Hilo", hilo, "ha terminado\n")

for i in range(1,12):    
    h = threading.Thread(target=imprimir, args=(i,))
    h.start()
    h.join()

print("FIn")