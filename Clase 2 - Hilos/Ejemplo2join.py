import threading

def tarea1():
    for i in range(5):
        print("Hilo A: A",i)

def tarea2():
    for i in range(5):
        print("Hilo B: B",i)

h1=threading.Thread(target=tarea1)
h2=threading.Thread(target=tarea2)

h1.start()
h2.start()

for i in range(5):
    print("Hilo principal, P",i)

h1.join()
h2.join()    
print("Fin principal")