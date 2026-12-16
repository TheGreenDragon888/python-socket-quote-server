import socket
import random

def main():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_socket:
        client_socket.connect(("localhost", 8080))
        for i in range(random.randint(1, 3)):  # Send a random number of requests (between 1 and 3)
            client_socket.sendall("RANDOM".encode())  # Send "RANDOM" request to the server
            data = client_socket.recv(1024)  # Receive the random quote from the server
            print(data.decode())  # Print the received quote

if __name__ == "__main__":
    main()