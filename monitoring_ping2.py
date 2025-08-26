import streamlit as st
from datetime import datetime
import os
import platform
import concurrent.futures  # Untuk konkurensi

# Fungsi ping yang bisa jalan di Windows & Linux
def ping(h):
    param = "-n 3" if platform.system().lower() == "windows" else "-c 3"
    cmd = os.popen(f"ping {param} {h}")
    res = cmd.read()
    
    if "3 received" in res or "TTL=" in res:  # Cek keberhasilan
        return h, True
    return h, False

# Fungsi untuk membaca daftar IP dari file
def baca_daftar_ip(file_path):
    try:
        with open(file_path, 'r') as file:
            return [ip.strip() for ip in file.readlines() if ip.strip()]
    except FileNotFoundError:
        st.error(f"File {file_path} tidak ditemukan.")
        return []

# Cek file host.cfg, kalau ada baca isinya
file_path = "host.cfg"
if os.path.exists(file_path):
    daftar_ip = baca_daftar_ip(file_path)
else:
    daftar_ip = ["8.8.8.8", "1.1.1.1", "google.com"]  # IP default

# Judul aplikasi
st.title("Aplikasi Monitoring Jaringan Berbasis Ping (Multi-Threading)")

# Menampilkan daftar IP dalam tabel
if daftar_ip:
    st.write("Daftar IP yang akan dimonitor:")
    for i, host in enumerate(daftar_ip, start=1):
        st.write(f"{i}. {host}")

# Tombol untuk memulai ping
if st.button("Mulai Monitoring"):
    st.write(f"Mulai : {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    results_placeholder = st.empty()  # Untuk update hasil secara real-time
    
    results = []
    
    # Menggunakan ThreadPoolExecutor untuk menjalankan ping secara paralel
    with concurrent.futures.ThreadPoolExecutor() as executor:
        future_to_ip = {executor.submit(ping, ip): ip for ip in daftar_ip}
        
        for future in concurrent.futures.as_completed(future_to_ip):
            ip, success = future.result()
            if success:
                results.append(f"✅ Ping ke {ip} berhasil!")
            else:
                results.append(f"❌ Gagal menghubungi {ip}. Host tidak ditemukan atau tidak dapat dijangkau.")
    
    results_placeholder.write("\n".join(results))  # Menampilkan semua hasil sekaligus

    st.write(f"Selesai: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
