import socket
# Membuat socket UDP
server_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
# Bind server ke alamat IP dan port
server_socket.bind(('localhost', 12345))
print("Server menunggu pesan...")
# Menerima data dari client
data, client_address = server_socket.recvfrom(1024)
print(f"Pesan dari {client_address}: {data.decode()}")
# Menutup socket
server_socket.close()
