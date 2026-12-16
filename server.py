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

        # Sets a timeout to prevent script killing while waiting for a client
        server_socket.settimeout(1.0)

        try:
            while True:
                # Catch timeout errors to prevent ending the script early while waiting for a client connection
                try:
                    client_socket, address = server_socket.accept()
                except socket.timeout:
                    continue  # Continue waiting for a client connection

                # Try statement to catch any errors that may occur while communicating with the client
                try:
                    with client_socket:
                        # Client socket connection
                        print(f"Connection from {address} has been established.")

                        # Loop until the client disconnects
                        while True:
                            data = client_socket.recv(1024)  # Receive data from the client
                            if not data: # Exit the loop if no data is received (client disconnected)
                                print(f"Connection from {address} has been closed.")
                                break

                            command = data.decode().strip()  # Decode the received data and remove whitespace
                            print(f"Received request: {command}")

                            # Command match-case list
                            match command:
                                case "RANDOM":
                                    random_quote = random.choice(quotes)
                                    client_socket.sendall(random_quote.encode())  # Send the random quote back to the client
                                case _:
                                    client_socket.sendall(f"Unknown command: {command}".encode())

                except OSError as error:
                    print(f"Error occurred while communicating with {address}: {error}")
        except KeyboardInterrupt:
            print("Server is shutting down.")

if __name__ == "__main__":
    main()