# import requests
# from bs4 import BeautifulSoup

# url = "https://www.detik.com"
# res = requests.get(url)
# soup = BeautifulSoup(res.text, "html.parser")
# titles = soup.find_all("h2")
# for title in titles:
#     print(title.text)
import requests
from bs4 import BeautifulSoup

url = "https://quotes.toscrape.com/"
res = requests.get(url)
soup = BeautifulSoup(res.text, "html.parser")
page = 1
next_page = soup.find('li',{"class":"next"})
quotes = soup.find_all("div",{"class":"quote"})


no = 1

for quote in quotes:
    try:
       spans = quote.find('span',{"class":"text"})
       print(f"{no}. {spans.text}\n")
       no = no + 1
    except:
       pass
page = page + 1
while next_page:

   url = f"https://quotes.toscrape.com/page/{page}"
   res = requests.get(url)
   soup = BeautifulSoup(res.text, "html.parser")
   next_page = soup.find('li',{"class":"next"})
   quotes = soup.find_all("div",{"class":"quote"})
   for quote in quotes:
        try:
            spans = quote.find('span',{"class":"text"})
            print(f"{no}. {spans.text}\n")
            no = no + 1
        except:
            pass
   page = page + 1

# # from selenium import webdriver
# # from selenium.webdriver.common.by import By
# # import time

# # # Inisialisasi browser
# # driver = webdriver.Chrome()  # pastikan chromedriver tersedia
# # # Buka halaman web
# # driver.get("https://www.detik.com")
# # # Tunggu sebentar agar JavaScript sempat jalan
# # time.sleep(3)
# # # Ambil semua kutipan (quotes)
# # quotes = driver.find_elements(By.CLASS_NAME, "text")

# # # Tampilkan kutipan
# # for quote in quotes:
# #     print(quote.text)

# # # Tutup browser
# # driver.quit()

# from selenium import webdriver
# from selenium.webdriver.common.by import By
# import time

# driver = webdriver.Chrome()
# driver.get("https://www.facebook.com/login")
# time.sleep(5)  # login manual dulu

# search_name = "dimas joyo"
# search_url = f"https://www.facebook.com/search/people/?q={search_name}"
# driver.get(search_url)
# time.sleep(5)

# # Gagal ambil gambar karena struktur FB dinamis & protektif
# images = driver.find_elements(By.TAG_NAME, "img")
# for img in images:
#     print(img.get_attribute("src"))

# driver.quit()
