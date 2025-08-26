import hashlib
import random

def hash_number(number):
    return hashlib.sha256(str(number).encode()).hexdigest()

def main():
    secret_number = random.randint(1, 100)
    hashed_secret = hash_number(secret_number)
    
    print("Selamat datang di Tebak Angka Pakai Crypto Hash!")
    print("Komputer telah memilih angka rahasia antara 1 dan 100.")
    print(f"Hash dari angka rahasia: {hashed_secret}")
    
    while True:
        try:
            guess = int(input("Tebak angka: "))
            if guess < 1 or guess > 100:
                print("Tebak angka antara 1 dan 100 saja!")
                continue
            
            if guess == secret_number:
                print("Selamat! Tebakanmu benar!")
                break
            else:
                print(f"Hash dari tebakanmu: {hash_number(guess)}")
                print("Coba lagi!")
        except ValueError:
            print("Masukkan angka yang valid!")

if __name__ == "__main__":
    main()
