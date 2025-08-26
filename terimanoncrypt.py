import socket

# Buat koneksi TCP ke server
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect(('localhost', 8888))

try:
    client_socket.sendall(b"Halo server, ini client tanpa SSL!\n")
    response = client_socket.recv(1024)
    print("Balasan server:", response.decode())
finally:
    client_socket.close()