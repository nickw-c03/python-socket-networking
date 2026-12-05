import socket  # Import socket module for networking.

SERVER_IP = "127.0.0.1"   # The server’s IP address.
SERVER_PORT = 8081        # Must match the UDP server port.
address = (SERVER_IP, SERVER_PORT)

# Create a UDP socket.
# AF_INET = IPv4, SOCK_DGRAM = UDP
socket_client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

while True:
    message = input("Enter your name and message > ")

    # Type "quit" to end the session.
    if message.lower() == "quit":
        break

    # Send the message to the server.
    socket_client.sendto(message.encode('utf-8'), address)

    # Receive the response from the server.
    response_server, addr = socket_client.recvfrom(4096)
    print("Response from the server =>", response_server.decode())

# Close the client socket.
socket_client.close()
