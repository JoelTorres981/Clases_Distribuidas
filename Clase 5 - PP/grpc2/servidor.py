import grpc
from concurrent import futures

import conversion_pb2
import conversion_pb2_grpc

class ConversionServidor (
    conversion_pb2_grpc.ConversionServicer
):
    def Celsius(self, request, context):
        
        resultado = (request.a - 32)/1.8

        return conversion_pb2.Resultado(
            r = resultado
        )
    
    def Fahrenheit(self, request, context):

        resultado = (request.a * 1.8) + 32

        return conversion_pb2.Resultado(
            r = resultado
        )
    
servidor = grpc.server(futures.ThreadPoolExecutor(max_workers=10))

conversion_pb2_grpc.add_ConversionServicer_to_server(
    ConversionServidor(),
    servidor
)

servidor.add_insecure_port('[::]:5000')

servidor.start()

print("Servidor gRPC ejecutandose....")

servidor.wait_for_termination()