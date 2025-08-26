import socket
import time
import platform
import psutil
from datetime import datetime

def get_system_info():
    hostname = platform.node()
    cpu = psutil.cpu_percent()
    mem = psutil.virtual_memory().percent
    waktu = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    return f"{waktu} | {hostname} | CPU: {cpu}% | RAM: {mem}%"

username = input("Username: ")
password = input("Password: ")

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(('192.168.152.194', 9000))  # ganti IP jika server berbeda

# Kirim username dan password
auth_data = f"{username}:{password}"
client.send(auth_data.encode())

# Cek respon autentikasi
auth_response = client.recv(1024).decode()
if auth_response != "OK":
    print("Autentikasi gagal. Koneksi ditolak.")
    client.close()
else:
    try:
        while True:
            data = get_system_info()
            client.send(data.encode())
            time.sleep(10)
    except KeyboardInterrupt:
        print("Monitoring dihentikan.")
    finally:
        client.close()