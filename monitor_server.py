import socket
import threading

def handle_client(conn, addr):
    print(f"[TERHUBUNG] {addr}")
    
    with open("log.txt", "a") as log_file:
        while True:
            try:
                data = conn.recv(1024).decode()
                if not data:
                    break
                log_entry = f"[{addr}] {data}\n"
                print(log_entry.strip())
                log_file.write(log_entry)
            except:
                break

    conn.close()
    print(f"[PUTUS] {addr}")

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(('0.0.0.0', 9000))  # Bisa menerima koneksi dari banyak IP
server.listen()

print("[SERVER AKTIF] Menunggu koneksi...")

while True:
    conn, addr = server.accept()
    thread = threading.Thread(target=handle_client, args=(conn, addr))
    thread.start()  