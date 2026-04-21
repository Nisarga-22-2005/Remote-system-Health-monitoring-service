import socket
import ssl

HOST = "127.0.0.1"
PORT = 4444

context = ssl.create_default_context()
context.check_hostname = False
context.verify_mode = ssl.CERT_NONE

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

secure_client = context.wrap_socket(client, server_hostname=HOST)

secure_client.connect((HOST, PORT))

secure_client.send("Hello Secure Server".encode())

data = secure_client.recv(1024)

print("Server:", data.decode())

secure_client.close()