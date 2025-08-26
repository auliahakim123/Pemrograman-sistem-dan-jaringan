import socket
import time
import psutil

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
target = ("192.168.89.60", 11000)  # Ganti dengan IP laptop lo yang jalanin Docker

while True:
    cpu = psutil.cpu_percent()
    mem = psutil.virtual_memory().used // (1024 * 1024)  # Convert ke MB
    message = f"cpu_usage {cpu}\nmemory_usage {mem}"
    sock.sendto(message.encode(), target)
    print("Sent:", message)
    time.sleep(10)  # kirim tiap 10 detik
