# client.py
import requests
import socket
import psutil
from datetime import datetime

hostname = socket.gethostname()
cpu = psutil.cpu_percent(interval=1)
memory = psutil.virtual_memory().percent
disk = psutil.disk_usage('/').percent
timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

data = {
    "hostname": hostname,
    "cpu": cpu,
    "memory": memory,
    "disk": disk,
    "timestamp": timestamp
}

url = "http://10.0.0.243:5000/monitor"
res = requests.post(url, json=data)
print("Status:", res.status_code)
print("Response:", res.json())