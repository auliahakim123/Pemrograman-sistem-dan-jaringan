import requests
from bs4 import BeautifulSoup

def cari_buku(keyword):
    url = "https://library.nurulfikri.ac.id/index.php?p=search"
    data = {
        'keywords': keyword
    }

    response = requests.post(url, data=data)
    
    if response.status_code == 200:
        soup = BeautifulSoup(response.text, 'html.parser')
        hasil = soup.find_all('li', class_='list-group-item')

        if not hasil:
            print("Buku tidak ditemukan.")
            return

        print(f"\nHasil pencarian untuk: '{keyword}'\n")
        for i, item in enumerate(hasil[:10], 1):  # tampilkan max 10 hasil
            judul_tag = item.find('h4', class_='title')
            link_tag = judul_tag.find('a') if judul_tag else None
            penulis_tag = item.find('div', class_='author')
            
            judul = link_tag.text.strip() if link_tag else 'Judul tidak ditemukan'
            link = link_tag['href'] if link_tag and 'href' in link_tag.attrs else 'Link tidak tersedia'
            penulis = penulis_tag.text.strip() if penulis_tag else 'Penulis tidak diketahui'

            print(f"{i}. {judul}")
            print(f"   Penulis: {penulis}")
            print(f"   Link: https://library.nurulfikri.ac.id{link}\n")
    else:
        print("Gagal mengakses website.")

if __name__ == "__main__":
    kata_kunci = input("Masukkan kata kunci pencarian buku: ")
    cari_buku(kata_kunci)
