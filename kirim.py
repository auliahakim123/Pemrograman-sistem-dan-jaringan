import pyautogui
import time

# Waktu jeda antar aksi
pyautogui.PAUSE = 0.5

# Tunggu buka WA
time.sleep(5)

# Klik search bar (koordinat bisa lo sesuaikan, ini contoh)
pyautogui.click(x=200, y=100)  # titik pencarian kontak
pyautogui.write("Mao Sama")
pyautogui.press("enter")

# Tunggu sebentar
time.sleep(1)

# Ketik pesan
pyautogui.write("Halo bro, ini dari Python + PowerShell 😎")
pyautogui.press("enter")
