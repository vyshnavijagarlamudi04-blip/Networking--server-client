import socket

HOST = 'localhost'
PORT = 12345

client_sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_sock.connect((HOST, PORT))

print(f"Connected to server {HOST}:{PORT}")

while True:
    msg = input("Client: ")
    client_sock.sendall(msg.encode())

    if msg.lower() == "exit":
        print("Chat ended by client.")
        break

    data = client_sock.recv(1024).decode()
    if not data:
        print("Server disconnected.")
        break
    print("Server:", data)

    if data.lower() == "exit":
        print("Chat ended by server.")
        break

client_sock.close()
