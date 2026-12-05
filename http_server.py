import socket  # Import the socket module so we can create and use network sockets.

# Create a TCP socket using IPv4 addressing.
# AF_INET = IPv4, SOCK_STREAM = TCP
mySocket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Bind the socket to the local IP address (127.0.0.1) and port number (8080).
# This tells the OS: "Send traffic for this IP:port to this socket."
mySocket.bind(('127.0.0.1', 8080))

# Put the socket into listening mode so it can accept incoming connections.
# The 5 means it can queue up to 5 incoming connection requests.
mySocket.listen(5)

while True:
    print('HTTP Server started. Waiting and listening for connections')

    # Accept an incoming connection.
    (recvSocket, address) = mySocket.accept()
    print('HTTP request received from:', address)

    # Receive up to 1024 bytes of data from the client (the HTTP request)
    request_data = recvSocket.recv(1024)
    print(request_data.decode())  # Show the raw HTTP request in the console.

    # Send back a basic HTTP 200 OK response with your name.
    response = (
        "HTTP/1.1 200 OK\r\n"
        "Content-Type: text/html\r\n"
        "\r\n"
        "<html><body><h1>MIS 443. Student Name is: Nicholas Waits-Cabrales</h1></body></html>\r\n"
    )

    recvSocket.send(response.encode('utf-8'))
    recvSocket.close()
