import psutil
import json
from datetime import datetime
from ftplib import FTP  # Ganti dari FTP_TLS ke FTP biasa
import socket

# --- Konfigurasi FTP ---
FTP_HOST = "192.168.99.214"
FTP_USER = "myuser"
FTP_PASS = "mypassword"
REMOTE_PATH = "monitoring"

# --- Ambil data kinerja sistem ---
def get_system_info():
    return {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "cpu_usage": psutil.cpu_percent(interval=1),
        "memory_usage": psutil.virtual_memory().percent,
        "disk_usage": psutil.disk_usage('/').percent,
        "network_sent": psutil.net_io_counters().bytes_sent,
        "network_recv": psutil.net_io_counters().bytes_recv
    }

# --- Dapatkan nama file sesuai format tantangan ---
def generate_filename():
    computer_name = socket.gethostname().upper()
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M")
    return f"{computer_name}_{timestamp}.json"

# --- Simpan data ke file JSON ---
def save_to_json(data, filename):
    with open(filename, 'w') as file:
        json.dump(data, file, indent=4)

# --- Upload file ke FTP server (pakai FTP biasa) ---
def upload_to_ftp(local_filename, remote_filename):
    try:
        ftp = FTP()
        ftp.connect(FTP_HOST, 21)
        ftp.login(user=FTP_USER, passwd=FTP_PASS)  # Harus berhasil login
        ftp.cwd(REMOTE_PATH)

        with open(local_filename, 'rb') as file:
            ftp.storbinary(f'STOR {remote_filename}', file)

        ftp.quit()
        print(f" File '{local_filename}' berhasil diunggah sebagai '{remote_filename}'")
    except Exception as e:
        print(f" Gagal mengunggah file: {e}")

# --- Main Program ---
if __name__ == "__main__":
    filename = generate_filename()
    data = get_system_info()
    save_to_json(data, filename)
    upload_to_ftp(filename, filename)
