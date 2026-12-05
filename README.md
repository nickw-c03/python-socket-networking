# Python Socket Networking

Low-level networking in Python with the built-in `socket` module: a TCP-based HTTP server and client built from scratch, a UDP client/server pair, and DNS lookups. Built for **MIS 443 (University of Arizona)** to understand what actually happens on the wire beneath web browsers and apps.

## What's inside

| File | Protocol | What it does |
|---|---|---|
| `http_server.py` | TCP | A minimal web server on `127.0.0.1:8080` that accepts connections, prints the raw HTTP request, and returns an `HTTP/1.1 200 OK` response with an HTML page |
| `http_client.py` | TCP | Connects to the server and sends a hand-written HTTP `GET` request (`\r\n` line endings and all), then prints the response |
| `udp_server.py` | UDP | Listens on `127.0.0.1:8081`, receives datagrams from any client, and replies with a confirmation plus system info |
| `udp_client.py` | UDP | Interactive client: type a message, send it as a datagram, and print the server's reply (`quit` to exit) |
| `socket_data.py` | TCP | Opens a raw connection to a real website on port 80 and reads back the raw HTTP response bytes |
| `methods.py` | DNS | Hostname to IP, full DNS records, reverse lookup (`8.8.8.8`), FQDN, `getaddrinfo`, and service-name-to-port lookup |

## How to run

No installs needed, just Python 3.

**HTTP (TCP):** in two terminals
```bash
python http_server.py
python http_client.py
```
You can also open `http://127.0.0.1:8080` in a browser while the server is running.

**UDP:** in two terminals
```bash
python udp_server.py
python udp_client.py
```

**DNS lookups / raw web request:**
```bash
python methods.py
python socket_data.py
```

## Concepts demonstrated
- **TCP vs. UDP:** connection-oriented streams (`SOCK_STREAM`: `bind`, `listen`, `accept`, `connect`) vs. connectionless datagrams (`SOCK_DGRAM`: `sendto`, `recvfrom`)
- **HTTP at the byte level:** request line, headers, the blank line that ends the headers, and status codes
- **DNS resolution:** forward and reverse lookups, and how service names map to well-known ports
- **Client/server architecture:** ports, loopback (`127.0.0.1`), and listen backlogs

## Why it matters for security
The same traffic these scripts generate is what tools like **Wireshark** capture and what firewalls and IDS/IPS inspect. Building it by hand makes it easier to read packet captures, see why plaintext HTTP is visible on the network, and understand how port-based filtering works.

## Fix
Originally the UDP server sent two separate replies per message while the client read only one, so every reply after the first arrived one message late. The server now sends a single combined reply, which keeps the client and server in sync.
