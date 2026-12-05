import socket  # Importing the socket module to create a network connection.

# The host (server) we want to connect to.
webhost = '127.0.0.1'  # Localhost means our own computer.

# The port number the server is listening on.
webport = 8080  # Must match the port in http_server.py

print("Contacting %s on port %d ..." % (webhost, webport))

# Create a TCP socket (IPv4, stream-based connection)
webclient = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Connect the client socket to the given host and port.
webclient.connect((webhost, webport))

# Send an HTTP GET request to the server.
# \r\n are carriage returns and newlines that follow HTTP format.
webclient.send(b"GET / HTTP/1.1\r\nHost: localhost\r\n\r\n")

# Receive the response from the server (up to 4096 bytes)
reply = webclient.recv(4096)

print("Response from %s:" % webhost)
print(reply.decode())  # Decode and print the server's reply.

# Close the client connection after receiving data
webclient.close()
