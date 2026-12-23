# AYMA RestoManage

**AYMA RestoManage** adalah aplikasi Sistem Manajemen Restoran yang dikembangkan untuk membantu proses pengelolaan operasional restoran secara terintegrasi. Sistem ini menyediakan pengelolaan menu, kategori, bahan baku, persediaan, pesanan, transaksi, pencatatan aktivitas, serta layanan evaluasi ulasan berbasis AI simulasi.

Aplikasi dikembangkan menggunakan Python, FastAPI, dan PostgreSQL dengan pendekatan arsitektur berlapis (*layered architecture*).

## 1. Fitur Utama

Berikut fitur utama yang tersedia dalam AYMA RestoManage:

- **Pengelolaan Kategori:** Mengelola data kategori menu restoran.
- **Pengelolaan Menu:** Menambahkan, melihat, memperbarui, dan menghapus data menu.
- **Pengelolaan Bahan Baku:** Mengelola informasi bahan baku yang digunakan restoran.
- **Pengelolaan Persediaan:** Mencatat pergerakan stok bahan baku.
- **Pengelolaan Pesanan:** Membuat, melihat, dan memperbarui status pesanan pelanggan.
- **Pengelolaan Transaksi:** Mencatat dan melihat transaksi pembayaran.
- **Audit Log:** Mencatat aktivitas permintaan pada sistem.
- **AI Review Evaluator:** Menyediakan evaluasi ulasan dengan mekanisme retry dan fallback.
- **WebSocket Monitoring:** Mendukung pemantauan komunikasi secara real-time.

## 2. Teknologi yang Digunakan

| Teknologi | Kegunaan |
|---|---|
| Python | Bahasa pemrograman backend |
| FastAPI | Framework REST API |
| PostgreSQL | Sistem manajemen basis data |
| SQLAlchemy | ORM untuk pengelolaan database |
| Pydantic | Validasi data |
| Alembic | Migrasi database |
| Pytest | Pengujian otomatis |
| Node.js | Menjalankan layanan WebSocket |
| WebSocket | Komunikasi real-time |

## 3. Struktur Proyek

```text
AYMA-RestoManage/
â”œâ”€â”€ .github/
â”‚   â””â”€â”€ workflows/
â”œâ”€â”€ backend/
â”‚   â”œâ”€â”€ app/
â”‚   â”‚   â”œâ”€â”€ business_logic/
â”‚   â”‚   â”œâ”€â”€ data_access/
â”‚   â”‚   â”œâ”€â”€ exceptions/
â”‚   â”‚   â”œâ”€â”€ interfaces/
â”‚   â”‚   â”œâ”€â”€ models/
â”‚   â”‚   â”œâ”€â”€ presentation/
â”‚   â”‚   â”œâ”€â”€ schemas/
â”‚   â”‚   â”œâ”€â”€ services/
â”‚   â”‚   â”œâ”€â”€ utils/
â”‚   â”‚   â”œâ”€â”€ config.py
â”‚   â”‚   â”œâ”€â”€ database.py
â”‚   â”‚   â””â”€â”€ main.py
â”‚   â”œâ”€â”€ migrations/
â”‚   â”œâ”€â”€ tests/
â”‚   â”œâ”€â”€ alembic.ini
â”‚   â””â”€â”€ rendering_demo.py
â”œâ”€â”€ docs/
â”œâ”€â”€ websocket-monitoring/
â”œâ”€â”€ .env.example
â”œâ”€â”€ .gitignore
â””â”€â”€ requirements.txt
```

## 4. Persyaratan Sistem

Sebelum menjalankan aplikasi, pastikan perangkat telah memiliki:

- Python 3.13 atau versi yang kompatibel.
- PostgreSQL.
- Git.
- Visual Studio Code atau editor kode lainnya.
- Node.js dan npm untuk layanan WebSocket.

## 5. Instalasi dan Konfigurasi

### 5.1 Clone Repository

Unduh proyek dari GitHub:

```bash
git clone https://github.com/andihasriayu/-AYMA-RestoManage.git AYMA-RestoManage
cd AYMA-RestoManage
```

### 5.2 Membuat Virtual Environment

Buat lingkungan virtual Python:

```bash
python -m venv backend/.venv
```

Aktifkan virtual environment menggunakan PowerShell:

```powershell
.\backend\.venv\Scripts\Activate.ps1
```

### 5.3 Instalasi Dependensi

Instal seluruh dependensi Python dari file `requirements.txt` yang berada di direktori utama proyek:

```bash
pip install -r requirements.txt
```

### 5.4 Konfigurasi Environment

Salin file `.env.example` ke dalam folder `backend` dengan nama `.env`:

```powershell
Copy-Item .env.example backend/.env
```

Buka file `backend/.env`, kemudian sesuaikan konfigurasi berikut:

```env
APP_NAME=AYMA RestoManage
APP_ENV=development
DEBUG=True

DB_HOST=localhost
DB_PORT=5432
DB_NAME=ayma_restomanage
DB_USER=postgres
DB_PASSWORD=your_database_password

SECRET_TOKEN=replace_with_your_secret_token
```

Sesuaikan `DB_PASSWORD` dengan password PostgreSQL yang digunakan pada perangkat masing-masing. Ganti juga `SECRET_TOKEN` dengan nilai rahasia yang sesuai.

**Penting:** Jangan mengunggah file `.env` ke GitHub karena berisi informasi konfigurasi dan kredensial pribadi. Gunakan `.env.example` sebagai contoh konfigurasi.

## 6. Persiapan Database

Pastikan PostgreSQL sudah aktif.

Buat database dengan nama:

```sql
CREATE DATABASE ayma_restomanage;
```

Sesuaikan nama database, username, dan password dengan konfigurasi pada `backend/.env`.

## 7. Migrasi Database

Masuk ke direktori backend:

```powershell
cd backend
```

Jalankan migrasi database menggunakan Alembic:

```bash
alembic upgrade head
```

Perintah tersebut digunakan untuk menerapkan seluruh migrasi database yang tersedia.

## 8. Menjalankan Aplikasi

Pastikan terminal berada di dalam folder `backend` dan virtual environment sudah aktif.

Jalankan server FastAPI menggunakan perintah:

```bash
python -m uvicorn app.main:app --reload
```

Jika berhasil, backend dapat diakses melalui:

```text
http://127.0.0.1:8000
```

## 9. Dokumentasi API

AYMA RestoManage menyediakan dokumentasi REST API melalui Swagger UI.

Buka alamat berikut pada browser:

```text
http://127.0.0.1:8000/docs
```

Dokumentasi API alternatif dapat diakses melalui:

```text
http://127.0.0.1:8000/redoc
```

Dokumentasi endpoint yang telah disusun dalam proyek juga tersedia pada:

```text
docs/api-documentation.md
```

## 10. Health Check

Untuk memeriksa kondisi aplikasi, buka endpoint:

```text
http://127.0.0.1:8000/health
```

Endpoint ini digunakan untuk memeriksa status kesehatan aplikasi dan koneksi database sesuai implementasinya.

## 11. Pengujian Otomatis

Pengujian backend menggunakan Pytest.

Dari direktori utama proyek, jalankan:

```bash
pytest backend/tests -v
```

Perintah tersebut menjalankan pengujian yang tersedia di dalam direktori `backend/tests`.

## 12. Keamanan dan Pengelolaan Konfigurasi

Beberapa hal yang perlu diperhatikan ketika menggunakan proyek:

1. Simpan konfigurasi database dan token rahasia pada file `.env`.
2. Jangan mengunggah file `.env` ke repository publik.
3. Gunakan `.env.example` sebagai panduan konfigurasi.
4. Pastikan PostgreSQL aktif sebelum menjalankan backend.
5. Gunakan virtual environment untuk mengelola dependensi Python.

## 13. Dokumentasi Tambahan

Dokumentasi teknis proyek tersedia di dalam folder `docs/`, meliputi dokumentasi API, arsitektur sistem, kebutuhan produk, diagram, dan audit log sesuai berkas yang tersedia pada repository.

---

**AYMA RestoManage**
*Sistem Manajemen Restoran*

Dikembangkan sebagai proyek Tugas Besar Pemrograman Lanjut.
