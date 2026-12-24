import socket

server_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server_socket.bind(('127.0.0.1', 12345))

print("DNS Server started")

while True:
    domain, client_address = server_socket.recvfrom(1024)
    domain = domain.decode()

    print("Received domain:", domain)

    try:
        ip_address = socket.gethostbyname(domain)
        server_socket.sendto(ip_address.encode(), client_address)
    except socket.gaierror:
        server_socket.sendto("Domain not found", client_address)