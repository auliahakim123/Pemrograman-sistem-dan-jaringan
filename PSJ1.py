import csv


file_name = "data_pengguna.csv"

def input_data():
    nama = input("Masukkan Nama: ")
    umur = input("Masukkan Umur: ")
    berat_badan = input("Masukkan Berat Badan (kg): ")
    
   
    with open(file_name, mode='a', newline='') as file:
        writer = csv.writer(file)
        writer.writerow([nama, umur, berat_badan])
    
    print("Data berhasil disimpan!\n")
    
    
    try:
        with open(file_name, mode='x', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(["Nama", "Umur", "Berat Badan (kg)"])
    except FileExistsError:
        pass  # Jika file sudah ada, lanjutkan tanpa membuat header baru



while True:
    input_data()
    lanjut = input("Ingin memasukkan data lagi? (y/n): ").strip().lower()
    if lanjut != 'y':
        print("Terima kasih! Data tersimpan di", file_name)
        break
