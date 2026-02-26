import socket

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect(("127.0.0.1", 5000))

while True:
    message = input("Enter message: ")
    client_socket.send(message.encode())

    reply = client_socket.recv(1024).decode()
    print("Server:", reply)

client_socket.close()