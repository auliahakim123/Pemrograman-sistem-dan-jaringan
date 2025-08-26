import multiprocessing
import time

def print_square(n):
    print(f"Square of {n}: {n*n}")
    time.sleep(1)

def print_cube(n):
    print(f"Cube of {n}: {n*n*n}")
    time.sleep(1)

if __name__ == "__main__":
    num = 4

    # Membuat dua proses
    p1 = multiprocessing.Process(target=print_square, args=(num,))
    p2 = multiprocessing.Process(target=print_cube, args=(num,))

    # Memulai proses
    p1.start()
    p2.start()

    # Menunggu kedua proses selesai
    p1.join()
    p2.join()

    print("Both processes finished execution!")
h