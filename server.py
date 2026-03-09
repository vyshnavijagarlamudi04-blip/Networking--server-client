import socket

HOST = 'localhost'   # or '' for all network interfaces
PORT = 12345

# Create socket
server_sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_sock.bind((HOST, PORT))
server_sock.listen(1)

print(f"Server listening on {HOST}:{PORT} ...")
conn, addr = server_sock.accept()
print("Connected by", addr)

while True:
    data = conn.recv(1024).decode()
    if not data:
        print("Client disconnected.")
        break
    print("Client:", data)

    reply = input("Server: ")
    conn.sendall(reply.encode())

    if reply.lower() == "exit":
        print("Chat ended by server.")
        break

conn.close()
