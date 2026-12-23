# DOKUMENTASI REST API AYMA RESTOMANAGE

## 1. Informasi Umum

AYMA RestoManage merupakan sistem manajemen restoran yang menggunakan FastAPI sebagai backend dan PostgreSQL sebagai basis data. REST API digunakan untuk mengelola kategori, menu, bahan baku, persediaan, pesanan, transaksi, audit log, dan evaluasi ulasan pelanggan.

**Base URL:** `http://127.0.0.1:8000`

**Format data:** JSON

**Dokumentasi interaktif:** `/docs`

## 2. Daftar Endpoint API

### 2.1 Categories

| Method | Endpoint | Fungsi |
|---|---|---|
| GET | `/categories/` | Menampilkan seluruh kategori |
| GET | `/categories/{category_id}` | Menampilkan kategori berdasarkan ID |
| POST | `/categories/` | Menambahkan kategori |
| PUT | `/categories/{category_id}` | Memperbarui kategori |
| DELETE | `/categories/{category_id}` | Menghapus kategori |

### 2.2 Ingredients

| Method | Endpoint | Fungsi |
|---|---|---|
| GET | `/ingredients/` | Menampilkan seluruh bahan baku |
| GET | `/ingredients/{ingredient_id}` | Menampilkan bahan baku berdasarkan ID |
| POST | `/ingredients/` | Menambahkan bahan baku |
| PUT | `/ingredients/{ingredient_id}` | Memperbarui bahan baku |
| DELETE | `/ingredients/{ingredient_id}` | Menghapus bahan baku |

### 2.3 Menus

| Method | Endpoint | Fungsi |
|---|---|---|
| GET | `/menus/` | Menampilkan seluruh menu |
| GET | `/menus/{menu_id}` | Menampilkan menu berdasarkan ID |
| POST | `/menus/` | Menambahkan menu |
| PUT | `/menus/{menu_id}` | Memperbarui menu |
| DELETE | `/menus/{menu_id}` | Menghapus menu |

### 2.4 Inventory Movements

| Method | Endpoint | Fungsi |
|---|---|---|
| GET | `/inventory-movements/` | Menampilkan riwayat pergerakan persediaan |
| GET | `/inventory-movements/{movement_id}` | Menampilkan pergerakan persediaan berdasarkan ID |
| POST | `/inventory-movements/` | Mencatat pergerakan persediaan |

### 2.5 Orders

| Method | Endpoint | Fungsi |
|---|---|---|
| GET | `/orders/` | Menampilkan seluruh pesanan |
| GET | `/orders/{order_id}` | Menampilkan pesanan berdasarkan ID |
| POST | `/orders/` | Membuat pesanan |
| GET | `/orders/{order_id}/items` | Menampilkan item dalam pesanan |
| PATCH | `/orders/{order_id}/status` | Memperbarui status pesanan |

### 2.6 Transactions

| Method | Endpoint | Fungsi |
|---|---|---|
| GET | `/transactions/` | Menampilkan seluruh transaksi |
| GET | `/transactions/{transaction_id}` | Menampilkan transaksi berdasarkan ID |
| POST | `/transactions/` | Mencatat transaksi |

### 2.7 Audit Logs

| Method | Endpoint | Fungsi |
|---|---|---|
| GET | `/audit-logs/` | Menampilkan riwayat audit log |
| GET | `/audit-logs/summary` | Menampilkan ringkasan audit log |

### 2.8 AI Review Evaluator

| Method | Endpoint | Fungsi |
|---|---|---|
| POST | `/reviews/evaluate` | Mengevaluasi ulasan pelanggan |
| POST | `/reviews/evaluate-with-retry` | Mengevaluasi ulasan menggunakan mekanisme retry dan fallback |

## 3. Format Request dan Response

API menggunakan format JSON untuk pertukaran data. Struktur request dan response mengikuti model Pydantic yang ditentukan pada masing-masing modul.

Contoh response GET `/categories/`:

```json
[
  {
    "id": 1,
    "name": "Makanan",
    "description": "Kategori makanan utama restoran"
  },
  {
    "id": 2,
    "name": "Dessert Premium",
    "description": "Kategori makanan penutup premium"
  }
]
```

## 4. Kode Status HTTP

| Kode | Keterangan |
|---|---|
| 200 | Permintaan berhasil diproses |
| 201 | Data berhasil dibuat |
| 400 | Permintaan tidak dapat diproses karena kesalahan data atau aturan aplikasi |
| 404 | Data atau endpoint tidak ditemukan |
| 422 | Validasi request gagal |
| 500 | Terjadi kesalahan internal server |

Kode status aktual bergantung pada kondisi permintaan dan penanganan error masing-masing endpoint.

## 5. Akses Dokumentasi API

Dokumentasi interaktif tersedia melalui Swagger UI pada alamat:

`http://127.0.0.1:8000/docs`

Swagger UI dapat digunakan untuk melihat endpoint, memeriksa skema request dan response, serta mencoba operasi API.

## 6. Catatan

Dokumentasi ini disusun berdasarkan pemeriksaan file router pada direktori `backend/app/presentation` dan registrasi router pada `backend/app/main.py`. Detail field request, response, dan aturan validasi mengikuti implementasi kode sumber masing-masing endpoint.