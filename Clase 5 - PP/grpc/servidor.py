# importamos la libreria
import grpc
from concurrent import futures # Importa herramientas para trabajar con varios hilos

# Se importa los archivos generados automaticamente
import calculadora_pb2
import calculadora_pb2_grpc

# Se crea la clase del servidor. Hereda de CalculadoraServicer, es la base generada automaticamente de proto
class CalculadoraServidor (
    calculadora_pb2_grpc.CalculadoraServicer
):
    def Sumar(self, request, context):

        resultado = request.a + request.b

        return calculadora_pb2.Resultado(
            resultado = resultado
        )
    def Restar(self, request, context):

        resultado = request.a - request.b

        return calculadora_pb2.Resultado(
            resultado = resultado
        )
    def Multiplicar(self, request, context):

        resultado = request.a * request.b

        return calculadora_pb2.Resultado(
            resultado = resultado
        )
    def Dividir(self, request, context):

        resultado = request.a//request.b

        return calculadora_pb2.Resultado(
            resultado = resultado
        )
    
# Crear el servidor gRPC. max_workers significa que puede atender hasta 10 tareas en paralelo
servidor = grpc.server(futures.ThreadPoolExecutor(max_workers=10))

# Registrar la clase CalculadoraServidor dentro del servidor gRPC. Pero no sabe que funciones ofrece
calculadora_pb2_grpc.add_CalculadoraServicer_to_server(
    CalculadoraServidor(),
    servidor
)

# Abre el puerto para recibir conexiones
# [::] significa que acepta conexiones desde cualquier direccion disponible
servidor.add_insecure_port('[::]:5000')

servidor.start()

print("Servidor gRPC ejecutandose....")

#Mantiene el servidor encendido esperando peticiones
servidor.wait_for_termination()