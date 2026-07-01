import grpc
import conversion_pb2
import conversion_pb2_grpc

cliente = grpc.insecure_channel(
    'localhost:5000'
)

stub = conversion_pb2_grpc.ConversionStub(
    cliente
)

print("--- Conversor ---\n1.De Fahrenheit a Celsius\n2.De Celsius a Fagrenheit")
opcion= input("Opcion: ")

if opcion == "1":
    A = int(input("Ingrese el valor en Fahrenheit a convertir : "))
    r1 = stub.Celsius(
        conversion_pb2.Operacion(a=A)
    )

    print(f"Los grados en Celsius es:\n {r1}")

elif opcion == "2":
    A = int(input("Ingrese el valor en Celsius a convertir: "))
    r1 = stub.Fahrenheit(
        conversion_pb2.Operacion(a=A)
    )

    print(f"Los grados en Fahrenheit es:\n {r1}")
