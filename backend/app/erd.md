# Dokumentasi Entity Relationship Diagram (ERD) AYMA RestoManage

## 1. Gambaran Umum

Entity Relationship Diagram (ERD) merupakan diagram yang menggambarkan struktur database serta hubungan antarentitas dalam suatu sistem. Pada AYMA RestoManage, ERD digunakan untuk menjelaskan hubungan antara data kategori, menu, bahan baku, persediaan, pesanan, transaksi, pengguna, dan aktivitas sistem.

Database AYMA RestoManage menggunakan PostgreSQL dengan bantuan SQLAlchemy ORM. Struktur database terdiri atas sembilan tabel utama yang saling berhubungan berdasarkan kebutuhan pengelolaan restoran.

Setiap tabel memiliki Primary Key (PK) sebagai identitas unik data. Beberapa tabel juga memiliki Foreign Key (FK) untuk menghubungkan data dengan tabel lainnya.

## 2. Daftar Entitas dan Atribut

### 2.1 Tabel Categories

Tabel `categories` digunakan untuk menyimpan informasi kategori menu restoran.

| Atribut | Tipe Data | Keterangan |
|---|---|---|
| id | Integer | PK, identitas kategori |
| name | String(100) | Nama kategori, wajib diisi dan unik |
| description | Text | Deskripsi kategori, boleh kosong |
| created_at | DateTime | Waktu pembuatan data |

### 2.2 Tabel Menus

Tabel `menus` digunakan untuk menyimpan informasi menu makanan dan minuman yang tersedia di restoran.

| Atribut | Tipe Data | Keterangan |
|---|---|---|
| id | Integer | PK, identitas menu |
| category_id | Integer | FK ke categories.id |
| name | String(150) | Nama menu |
| description | Text | Deskripsi menu |
| price | Numeric(12,2) | Harga menu |
| is_available | Boolean | Status ketersediaan menu |
| created_at | DateTime | Waktu pembuatan data |

### 2.3 Tabel Ingredients

Tabel `ingredients` digunakan untuk menyimpan informasi bahan baku yang digunakan dalam operasional restoran.

| Atribut | Tipe Data | Keterangan |
|---|---|---|
| id | Integer | PK, identitas bahan baku |
| name | String(150) | Nama bahan baku, unik |
| unit | String(30) | Satuan bahan baku |
| stock_quantity | Numeric(12,2) | Jumlah stok tersedia |
| minimum_stock | Numeric(12,2) | Batas minimum stok |
| created_at | DateTime | Waktu pembuatan data |

### 2.4 Tabel Inventory Movements

Tabel `inventory_movements` digunakan untuk mencatat perubahan atau pergerakan persediaan bahan baku.

| Atribut | Tipe Data | Keterangan |
|---|---|---|
| id | Integer | PK, identitas pergerakan stok |
| ingredient_id | Integer | FK ke ingredients.id |
| movement_type | String(20) | Jenis pergerakan stok |
| quantity | Numeric(12,2) | Jumlah bahan baku |
| notes | Text | Catatan pergerakan stok |
| created_at | DateTime | Waktu pencatatan |

### 2.5 Tabel Orders

Tabel `orders` digunakan untuk menyimpan informasi pesanan pelanggan.

| Atribut | Tipe Data | Keterangan |
|---|---|---|
| id | Integer | PK, identitas pesanan |
| customer_name | String(150) | Nama pelanggan |
| order_type | String(20) | Jenis pesanan |
| table_number | Integer | Nomor meja |
| order_status | String(30) | Status pesanan |
| total_amount | Numeric(12,2) | Total pembayaran |
| notes | Text | Catatan pesanan |
| created_at | DateTime | Waktu pembuatan pesanan |

Tabel ini memiliki aturan tambahan berupa `CheckConstraint` untuk memastikan jenis pesanan hanya menggunakan nilai `DINE_IN` atau `TAKEAWAY`. Pesanan DINE_IN harus memiliki nomor meja, sedangkan TAKEAWAY tidak menggunakan nomor meja.

### 2.6 Tabel Order Items

Tabel `order_items` digunakan untuk menyimpan rincian item menu dalam setiap pesanan.

| Atribut | Tipe Data | Keterangan |
|---|---|---|
| id | Integer | PK, identitas item pesanan |
| order_id | Integer | FK ke orders.id |
| menu_id | Integer | FK ke menus.id |
| quantity | Integer | Jumlah menu yang dipesan |
| unit_price | Numeric(12,2) | Harga satuan menu |
| subtotal | Numeric(12,2) | Total harga item |
| created_at | DateTime | Waktu pencatatan item |

Tabel ini memiliki aturan `CheckConstraint` yang memastikan jumlah menu yang dipesan lebih besar dari nol.

### 2.7 Tabel Transactions

Tabel `transactions` digunakan untuk menyimpan informasi pembayaran setiap pesanan.

| Atribut | Tipe Data | Keterangan |
|---|---|---|
| id | Integer | PK, identitas transaksi |
| order_id | Integer | FK ke orders.id dan bersifat unik |
| amount | Numeric(12,2) | Jumlah pembayaran |
| payment_method | String(50) | Metode pembayaran |
| payment_status | String(30) | Status pembayaran |
| paid_at | DateTime | Waktu pembayaran |
| created_at | DateTime | Waktu pembuatan transaksi |

Atribut `order_id` memiliki aturan unik sehingga satu pesanan hanya dapat memiliki maksimal satu transaksi.

### 2.8 Tabel Users

Tabel `users` digunakan untuk menyimpan informasi akun pengguna aplikasi.

| Atribut | Tipe Data | Keterangan |
|---|---|---|
| id | Integer | PK, identitas pengguna |
| full_name | String(150) | Nama lengkap |
| username | String(100) | Nama pengguna, unik |
| email | String(150) | Alamat email, unik |
| password_hash | String(255) | Password yang telah di-hash |
| role | String(30) | Peran pengguna |
| is_active | Boolean | Status keaktifan akun |
| created_at | DateTime | Waktu pembuatan akun |

### 2.9 Tabel Audit Logs

Tabel `audit_logs` digunakan untuk menyimpan catatan aktivitas request yang terjadi pada aplikasi.

| Atribut | Tipe Data | Keterangan |
|---|---|---|
| id | Integer | PK, identitas log |
| user_id | Integer | FK ke users.id, boleh kosong |
| ip_address | String(45) | Alamat IP pengguna |
| endpoint | String(255) | Endpoint yang diakses |
| method | String(10) | Metode HTTP |
| status_code | Integer | Kode status response |
| details | Text | Keterangan aktivitas |
| created_at | DateTime | Waktu pencatatan aktivitas |

## 3. Diagram Entity Relationship

Diagram berikut menggambarkan hubungan sembilan tabel pada database AYMA RestoManage.

```mermaid
erDiagram
    CATEGORIES ||--o{ MENUS : memiliki
    INGREDIENTS ||--o{ INVENTORY_MOVEMENTS : memiliki
    ORDERS ||--|{ ORDER_ITEMS : terdiri_dari
    MENUS ||--o{ ORDER_ITEMS : digunakan
    ORDERS ||--o| TRANSACTIONS : memiliki
    USERS ||--o{ AUDIT_LOGS : menghasilkan

    CATEGORIES {
        int id PK
        string name
        text description
        datetime created_at
    }

    MENUS {
        int id PK
        int category_id FK
        string name
        text description
        numeric price
        boolean is_available
        datetime created_at
    }

    INGREDIENTS {
        int id PK
        string name
        string unit
        numeric stock_quantity
        numeric minimum_stock
        datetime created_at
    }

    INVENTORY_MOVEMENTS {
        int id PK
        int ingredient_id FK
        string movement_type
        numeric quantity
        text notes
        datetime created_at
    }

    ORDERS {
        int id PK
        string customer_name
        string order_type
        int table_number
        string order_status
        numeric total_amount
        text notes
        datetime created_at
    }

    ORDER_ITEMS {
        int id PK
        int order_id FK
        int menu_id FK
        int quantity
        numeric unit_price
        numeric subtotal
        datetime created_at
    }

    TRANSACTIONS {
        int id PK
        int order_id FK
        numeric amount
        string payment_method
        string payment_status
        datetime paid_at
        datetime created_at
    }

    USERS {
        int id PK
        string full_name
        string username
        string email
        string password_hash
        string role
        boolean is_active
        datetime created_at
    }

    AUDIT_LOGS {
        int id PK
        int user_id FK
        string ip_address
        string endpoint
        string method
        int status_code
        text details
        datetime created_at
    }
```

## 4. Penjelasan Hubungan Antarentitas

### 4.1 Categories dan Menus

Hubungan antara `categories` dan `menus` adalah One-to-Many (1:N). Satu kategori dapat memiliki banyak menu, sedangkan setiap menu harus terhubung dengan satu kategori melalui `category_id`.

### 4.2 Ingredients dan Inventory Movements

Hubungan antara `ingredients` dan `inventory_movements` adalah One-to-Many (1:N). Satu bahan baku dapat memiliki banyak catatan pergerakan persediaan. Setiap catatan pergerakan stok harus mengacu pada satu bahan baku.

### 4.3 Orders dan Order Items

Hubungan antara `orders` dan `order_items` adalah One-to-Many (1:N). Satu pesanan dapat terdiri atas beberapa item menu. Setiap item pesanan harus memiliki referensi ke satu pesanan.

### 4.4 Menus dan Order Items

Hubungan antara `menus` dan `order_items` adalah One-to-Many (1:N). Satu menu dapat digunakan dalam banyak item pesanan. Setiap item pesanan mengacu pada satu menu.

### 4.5 Orders dan Transactions

Hubungan antara `orders` dan `transactions` adalah One-to-One opsional pada sisi transaksi (1:0..1). Satu pesanan dapat belum memiliki transaksi atau memiliki satu transaksi. Hal ini diterapkan melalui Foreign Key `order_id` yang memiliki constraint unik pada tabel `transactions`.

### 4.6 Users dan Audit Logs

Hubungan antara `users` dan `audit_logs` adalah One-to-Many (1:N). Satu pengguna dapat memiliki banyak catatan aktivitas. Namun, `user_id` pada tabel `audit_logs` bersifat nullable sehingga catatan aktivitas dapat disimpan tanpa harus terhubung dengan akun pengguna tertentu.

## 5. Penerapan Primary Key dan Foreign Key

Primary Key digunakan untuk mengidentifikasi setiap baris data secara unik. Pada database AYMA RestoManage, seluruh sembilan tabel memiliki atribut `id` sebagai Primary Key.

Foreign Key digunakan untuk menjaga hubungan antarentitas dan integritas referensial database. Penerapannya terdapat pada:

1. `menus.category_id` mengacu pada `categories.id`.
2. `inventory_movements.ingredient_id` mengacu pada `ingredients.id`.
3. `order_items.order_id` mengacu pada `orders.id`.
4. `order_items.menu_id` mengacu pada `menus.id`.
5. `transactions.order_id` mengacu pada `orders.id`.
6. `audit_logs.user_id` mengacu pada `users.id`.

## 6. Kesimpulan

Database AYMA RestoManage memiliki sembilan tabel utama yang dirancang untuk mendukung pengelolaan menu, kategori, bahan baku, persediaan, pesanan, transaksi, pengguna, dan pencatatan aktivitas sistem.

Penerapan Primary Key dan Foreign Key membantu menjaga integritas hubungan antarentitas. Penggunaan relasi One-to-Many dan One-to-One opsional memungkinkan data dikelola secara terstruktur sesuai kebutuhan operasional restoran.

Dengan adanya rancangan ERD, struktur database AYMA RestoManage menjadi lebih mudah dipahami, dikembangkan, dan dipelihara.