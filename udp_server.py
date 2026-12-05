# MIS 443 - Assignment 4
# UDP Server
# Student: Nicholas Waits-Cabrales
# This program creates a UDP server that listens for messages from a UDP client
# and replies with a confirmation message.

import socket, sys  # Import socket for networking and sys for system information.

# Define the server IP and port.
SERVER_IP = "127.0.0.1"     # Localhost (same computer)
SERVER_PORT = 8081          # Use a different port than HTTP (8080)

# Create a UDP socket.
# AF_INET = IPv4, SOCK_DGRAM = UDP
socket_server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

# Bind the socket to the IP address and port so it can receive data.
socket_server.bind((SERVER_IP, SERVER_PORT))

print(f"[*] UDP Server listening on {SERVER_IP}:{SERVER_PORT}")

while True:
    # Wait to receive data from any client (up to 4096 bytes)
    data, address = socket_server.recvfrom(4096)

    print(f"Message received from {address}: {data.decode()}")
    # Build one reply: a confirmation plus a short system response.
    # (Sending a single reply per message keeps the client and server in sync,
    # since the client reads exactly one response for each message it sends.)
    try:
        system_info = f"Hi from {sys.platform}"
    except Exception as e:
        system_info = str(e)

    response = f"I am the server accepting connections... {system_info}"
    socket_server.sendto(response.encode('utf-8'), address)
    print("Response sent:", response)
