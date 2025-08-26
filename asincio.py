import asyncio
import time
async def task(n, detik):
 print(f"Start task {n}")
 await asyncio.sleep(detik)
 print(f"End task {n}")
async def main():
 await asyncio.gather(task(1,4), task(2,6), task(3,1))
start = time.perf_counter()

asyncio.run(main())

end = time.perf_counter() - start
print(f"Waktu eksekusi {end} detik")