import requests
from bs4 import BeautifulSoup

# URL pencarian dengan kata kunci 'linux'
search_url = 'https://library.nurulfikri.ac.id/index.php?keywords=linux&p=search'

# Lakukan permintaan HTTP ke halaman pencarian
response = requests.get(search_url)
soup = BeautifulSoup(response.text, 'html.parser')

# Temukan semua link detail buku dari hasil pencarian
book_links = []
for a_tag in soup.find_all('a', href=True):
    href = a_tag['href']
    if 'p=show_detail' in href:
        # Pastikan link lengkap
        if href.startswith('http'):
            full_url = href
        else:
            full_url = 'https://library.nurulfikri.ac.id/' + href.lstrip('/')
        if full_url not in book_links:
            book_links.append(full_url)

# Ambil data judul dan pengarang dari setiap halaman detail buku
for link in book_links:
    book_response = requests.get(link)
    book_soup = BeautifulSoup(book_response.text, 'html.parser')

    # Ambil judul buku
    title_tag = book_soup.find('h4')
    title = title_tag.get_text(strip=True) if title_tag else 'Judul tidak ditemukan'

    # Ambil pengarang
    author_tag = book_soup.find('div', class_='panel-body')
    author = 'Pengarang tidak ditemukan'
    if author_tag:
        for p_tag in author_tag.find_all('p'):
            if 'Nama Orang' in p_tag.get_text():
                author = p_tag.get_text(strip=True).replace('Nama Orang;', '').strip()
                break

    print(f'Judul: {title}')
    print(f'Pengarang: {author}')
    print('---')
