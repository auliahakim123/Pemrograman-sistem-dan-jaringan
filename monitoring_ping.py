import streamlit as st
from datetime import datetime
import os


# Membuat fungsi ping
def ping(h):
      cmd = os.popen(f"ping -c 3 {h}")
      res = cmd.read()
      status = False
      if res.find("3 received") >= 0:
         status = True
      return status

# Fungsi untuk membaca daftar IP dari file
def baca_daftar_ip(file_path):
    try:
        with open(file_path, 'r') as file:
            ip_list = file.readlines()
        ip_list = [ip.strip() for ip in ip_list if ip.strip()]  # Menghapus spasi kosong dan baris kosong
        return ip_list
    except FileNotFoundError:
        st.error(f"File {file_path} tidak ditemukan.")
        return []

# File yang berisi daftar IP (gantilah path dengan lokasi file Anda)
file_path = "host.cfg"

# Membaca daftar IP
daftar_ip = baca_daftar_ip(file_path)

# Judul aplikasi
st.title("Aplikasi Monitoring Jaringan Berbasis Ping")

# Menampilkan daftar IP dalam tabel
if daftar_ip:
    st.write("Daftar IP yang akan dimonitor:")
    no = 1
    for host in daftar_ip:
       st.write(f"{no}. {host}")
       no = no + 1
     

# Tombol untuk memulai ping
if st.button("Mulai Monitoring"):
    # Membuat list untuk menampung hasil ping
    hasil_ping = []
    st.write(f"Mulai : {datetime.today()}")
    for ip in daftar_ip:
        response = ping(ip)
    
        if not response:
            st.error(f"Gagal menghubungi {ip}. Host tidak ditemukan atau tidak dapat dijangkau.")
        else:
            st.success(f"Ping ke {ip} berhasil! ({response})")
    st.write(f"Selesai: {datetime.today()}")
