import threading

def imprimir(hilo):
    for i in range(5):
        print(hilo,i)

h1=threading.Thread(target=imprimir,args=("Hilo A: A",))
h2=threading.Thread(target=imprimir,args=("Hilo B: B",))

h1.start()
h2.start()

imprimir("Hilo Principal, P")
