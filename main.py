"""
Workshop: Dasar Web Scraping dengan Python
Target: SMK Kelas 2
Hasil akhir: Mengambil daftar kutipan dari http://quotes.toscrape.com dan menyimpannya ke CSV
"""

import requests
from bs4 import BeautifulSoup
import pandas as pd
import time
import random
from fake_useragent import UserAgent

BASE_URL = "http://quotes.toscrape.com"

# ---------------------------------------------------
# 1. Fungsi untuk mengambil HTML dan membuat objek BeautifulSoup
# ---------------------------------------------------
def get_soup(url):
    ua = UserAgent()
    headers = {"User-Agent": ua.random}
    print(f"Mengambil halaman: {url}")
    # TODO: kirim request ke URL dan buat objek BeautifulSoup
    # Gunakan parser "lxml"
    # Hint: requests.get(url, headers=headers)
    # TODO: return objek soup
    pass


# ---------------------------------------------------
# 2. Fungsi untuk mem-parsing satu blok quote
# ---------------------------------------------------
def parse_quote_block(block):
    # TODO: ambil teks kutipan (class .text)
    # TODO: ambil nama author (class .author)
    # TODO: ambil semua tag (class .tags .tag)
    # TODO: kembalikan dictionary { "text": ..., "author": ..., "tags": ... }
    pass


# ---------------------------------------------------
# 3. Fungsi utama untuk scraping beberapa halaman
# ---------------------------------------------------
def scrape_quotes(max_pages=3):
    url = BASE_URL
    results = []
    page = 1

    while url and page <= max_pages:
        soup = get_soup(url)

        # TODO: cari semua elemen dengan class .quote
        quote_blocks = []  # ganti dengan hasil pencarian elemen

        for b in quote_blocks:
            data = parse_quote_block(b)
            results.append(data)

        # TODO: cari link "Next" (li.next > a)
        # jika ada, update url menjadi BASE_URL + href
        # jika tidak ada, set url = None
        # tambahkan delay random 1–2 detik agar tidak membebani server
        pass

        page += 1

    return results


# ---------------------------------------------------
# 4. Fungsi main untuk menjalankan proses scraping dan menyimpan hasil
# ---------------------------------------------------
def main():
    # TODO: panggil scrape_quotes dan simpan hasil ke variabel quotes
    quotes = []  # ganti dengan pemanggilan fungsi
    # TODO: ubah quotes jadi DataFrame dan simpan ke "quotes.csv"
    # Gunakan encoding="utf-8" dan index=False
    # TODO: tampilkan 5 data pertama untuk memastikan hasilnya
    pass


if __name__ == "__main__":
    main()
