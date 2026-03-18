import grpc
import hello_pb2
import hello_pb2_grpc
import time

def run():
    # IMPORTANT: use service name, not localhost
    channel = grpc.insecure_channel("grpc-server:50051")
    stub = hello_pb2_grpc.GreeterStub(channel)

    response = stub.SayHello(
        hello_pb2.HelloRequest(name="Docker")
    )
    print(response.message)

if __name__ == "__main__":
    time.sleep(2)  # give server time to start
    run()
