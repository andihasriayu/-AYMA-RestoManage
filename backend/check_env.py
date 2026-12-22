
import os
from dotenv import load_dotenv

# Membaca konfigurasi dari file .env
load_dotenv()

# Mengambil SECRET_TOKEN tanpa menampilkan nilainya
secret_token = os.getenv("SECRET_TOKEN")

if secret_token:
    print("SECRET_TOKEN berhasil dibaca.")
    print("Konfigurasi environment tersedia.")
else:
    print("SECRET_TOKEN belum dikonfigurasi.")
