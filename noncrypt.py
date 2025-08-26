import socket

# Setup socket
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind(('localhost', 8888))  # port bebas, tidak butuh izin root
server_socket.listen(5)

print("Menunggu koneksi di port 8888...")

while True:
    client_socket, addr = server_socket.accept()
    print(f"Terhubung dengan {addr}")

    try:
        data = client_socket.recv(1024).decode()
        print("Diterima dari client:", data)

        client_socket.sendall(b"Pesan diterima oleh server biasa.\n")
    finally:
        client_socket.close()