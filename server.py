import socket
import random

quotes = [
    '"Adam fell that men might be; and men are, that they might have joy." (2 Nephi 2:25)',
    '"Look unto me in every thought; doubt not, fear not." (D&C 6:36)',
    '"We love him, because he first loved us." (1 John 4:19)',
    '"For where your treasure is, there will your heart be also." (Matthew 6:21)',
    '"Trust in the Lord with all thine heart; and lean not unto thine own understanding." (Proverbs 3:5)'
]

def main():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:
        server_socket.bind(("localhost", 8080))
        server_socket.listen()
        while True:
            client_socket, address = server_socket.accept()
            with client_socket:
                print(f"Connection from {address} has been established.")
                data = client_socket.recv(1024)  # Receive data from the client
                print(f"Received request: {data.decode()}")
                random_quote = random.choice(quotes)
                client_socket.sendall(random_quote.encode())  # Send the random quote back to the client

if __name__ == "__main__":
    main()