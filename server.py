from concurrent import futures
import grpc
import hello_pb2
import hello_pb2_grpc

class Greeter(hello_pb2_grpc.GreeterServicer):
    def SayHello(self, request, context):
        for _ in range(3):
            try:
                return hello_pb2.SayHello(request, timeout=2.0)
            except grpc.RpcError:
                pass
        raise RuntimeError("gRPC call failed")
        # return hello_pb2.HelloReply(
        #     message=f"Hello, {request.name}!"
        # )

def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    hello_pb2_grpc.add_GreeterServicer_to_server(Greeter(), server)
    server.add_insecure_port("[::]:50051")
    server.start()
    server.wait_for_termination()

if __name__ == "__main__":
    serve()
