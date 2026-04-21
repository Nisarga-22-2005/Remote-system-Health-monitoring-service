import socket
import ssl

HOST = "127.0.0.1"
PORT = 4444

context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
context.load_cert_chain(certfile="cert.pem", keyfile="key.pem")

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen(5)

secure_server = context.wrap_socket(server, server_side=True)

print("SSL Server running...")

conn, addr = secure_server.accept()

print("Secure connection from:", addr)

data = conn.recv(1024)

print("Received:", data.decode())

conn.send("Secure connection established".encode())

conn.close()