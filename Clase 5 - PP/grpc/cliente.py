# Importa librerias
import grpc
import calculadora_pb2
import calculadora_pb2_grpc

# Crear el canal de comunicacion con el servidor
cliente = grpc.insecure_channel(
    '172.31.115.152:5000'
)

# Crear el stub. llamar a funciones remotas 
stub = calculadora_pb2_grpc.CalculadoraStub(
    cliente
)

print("--- Calculadora ---\n1.Suma\n2.Resta\n3.Multiplicacion\n4.Division")
opcion = input("Opcion: ")

if opcion == "1":
    A = int(input("Ingrese el primer valor: "))
    B = int(input("Ingrese el segundo valor: "))
    r1 = stub.Sumar(
        calculadora_pb2.Operacion(a=A, b=B)
    )

    print(f"La suma es: {r1}")
elif opcion == "2":
    A = int(input("Ingrese el primer valor: "))
    B = int(input("Ingrese el segundo valor: "))    
    r1 = stub.Restar(
        calculadora_pb2.Operacion(a=A, b=B)
    )

    print(f"La resta es: {r1}")
elif opcion == "3":
    A = int(input("Ingrese el primer valor: "))
    B = int(input("Ingrese el segundo valor: "))
    r1 = stub.Multiplicar(
        calculadora_pb2.Operacion(a=A, b=B)
    )

    print(f"La multiplicacion es: {r1}")
elif opcion == "4":
    A = int(input("Ingrese el primer valor: "))
    B = int(input("Ingrese el segundo valor: "))    
    r1 = stub.Dividir(
        calculadora_pb2.Operacion(a=A, b=B)
    )

    print(f"La division es: {r1}")
    