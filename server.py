import socket

def main():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:
        server_socket.bind(("localhost", 8080))
        server_socket.listen()
        client_socket, address = server_socket.accept()
        with client_socket:
            print(f"Connection from {address} has been established.")

if __name__ == "__main__":
    main()