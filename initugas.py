# from ping3 import ping
# import time

# def monitor_icmp_range(base_ip="192.168.99", start=1, end=254, delay=0.1):
#     print(f"Melacak status komputer dalam jaringan {base_ip}.1 sampai {base_ip}.{end}\n")
#     for i in range(start, end + 1):
#         host = f"{base_ip}.{i}"
#         response = ping(host, timeout=1)
#         if response is None:
#             print(f"❌ {host} - Mati (tidak merespons)")
#         else:
#             print(f"✅ {host} - Hidup ({response:.2f} ms)")
#         time.sleep(delay)

# if __name__ == "__main__":
#     monitor_icmp_range()

from ping3 import ping

def monitor_host(host="elena.nurulfikri.ac.id"):
    print(f"Melacak status host: {host}")
    response = ping(host, timeout=1)
    if response is None:
        print(f"❌ {host} - Mati (tidak merespons)")
    else:
        print(f"✅ {host} - Hidup ({response*1000:.2f} ms)")

if __name__ == "__main__":
    monitor_host()

