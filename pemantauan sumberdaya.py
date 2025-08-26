import csv
import psutil
import time
from datetime import datetime

file_name = "monitoring_sumberdaya.csv"

def file_is_empty(file_name):
    """Cek apakah file CSV kosong atau belum ada."""
    try:
        with open(file_name, "r") as file:
            return file.read().strip() == ""
    except FileNotFoundError:
        return True

def log_system_usage():
    """Merekam penggunaan CPU, RAM, dan Disk ke dalam file CSV."""
    cpu_usage = psutil.cpu_percent()
    ram_usage = psutil.virtual_memory().percent
    disk_usage = psutil.disk_usage('/').percent
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    with open(file_name, mode='a', newline='') as file:
        writer = csv.writer(file)
        
        # Tambahkan header jika file kosong
        if file_is_empty(file_name):
            writer.writerow(["Timestamp", "CPU Usage (%)", "RAM Usage (%)", "Disk Usage (%)"]) 
        
        # Tulis data penggunaan sumber daya
        writer.writerow([timestamp, cpu_usage, ram_usage, disk_usage])
    
    print(f"[{timestamp}] Data penggunaan sumber daya disimpan!")

# Jalankan pemantauan terus-menerus setiap 5 menit
print("Memulai pemantauan sumber daya komputer (CTRL + C untuk berhenti)...")
while True:
    log_system_usage()
    time.sleep(300)  # Tunggu 5 menit sebelum mencatat ulang
