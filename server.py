import socket

#socket (IPv4, TCP)
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server_socket.bind(("127.0.0.1", 5000))

server_socket.listen(5)
print("Server is listening...")

client_socket, addr = server_socket.accept()
print("Connected to:", addr)

while True:
    message = client_socket.recv(1024).decode()
    if not message:
        break

    print("Client:", message)
    reply = "Message received!"
    client_socket.send(reply.encode())

client_socket.close()
server_socket.close()