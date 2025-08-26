import socket
# Membuat socket UDP
client_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
# Mengirim data ke server
message = "Hello UDP Server!"
client_socket.sendto(message.encode(), ('localhost', 12345))
# Menutup socket
client_socket.close()
