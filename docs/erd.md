\# Entity Relationship Diagram (ERD) AYMA RestoManage



\## 1. Gambaran Umum



Entity Relationship Diagram (ERD) merupakan diagram yang menggambarkan hubungan antarentitas dalam suatu basis data. Pada aplikasi AYMA RestoManage, ERD digunakan untuk menjelaskan struktur database yang mendukung pengelolaan restoran, mulai dari kategori menu, menu makanan, bahan baku, persediaan, pesanan pelanggan, transaksi pembayaran, pengguna, hingga pencatatan aktivitas sistem.



Database AYMA RestoManage menggunakan PostgreSQL sebagai sistem manajemen basis data relasional. Setiap entitas memiliki Primary Key (PK) sebagai identitas unik dan Foreign Key (FK) untuk menghubungkan tabel yang saling berkaitan.



\## 2. Entitas dan Atribut



\### 2.1 Categories



Tabel `categories` digunakan untuk menyimpan kategori menu restoran.



| Atribut | Tipe Data | Keterangan |

|---|---|---|

| id | Integer | Primary Key |

| name | String(100) | Nama kategori, wajib diisi dan unik |

| description | Text | Deskripsi kategori, opsional |

| created\_at | DateTime | Waktu pembuatan data |



\### 2.2 Menus



Tabel `menus` digunakan untuk menyimpan informasi menu makanan dan minuman.



| Atribut | Tipe Data | Keterangan |

|---|---|---|

| id | Integer | Primary Key |

| category\_id | Integer | Foreign Key ke categories.id |

| name | String(150) | Nama menu |

| description | Text | Deskripsi menu, opsional |

| price | Numeric(12,2) | Harga menu |

| is\_available | Boolean | Status ketersediaan menu |

| created\_at | DateTime | Waktu pembuatan data |



\### 2.3 Ingredients



Tabel `ingredients` digunakan untuk menyimpan data bahan baku dan jumlah persediaan.



| Atribut | Tipe Data | Keterangan |

|---|---|---|

| id | Integer | Primary Key |

| name | String(150) | Nama bahan baku, unik |

| unit | String(30) | Satuan bahan baku |

| stock\_quantity | Numeric(12,2) | Jumlah stok tersedia |

| minimum\_stock | Numeric(12,2) | Batas minimum stok |

| created\_at | DateTime | Waktu pembuatan data |



\### 2.4 Inventory Movements



Tabel `inventory\_movements` digunakan untuk mencatat perubahan jumlah persediaan bahan baku.



| Atribut | Tipe Data | Keterangan |

|---|---|---|

| id | Integer | Primary Key |

| ingredient\_id | Integer | Foreign Key ke ingredients.id |

| movement\_type | String(20) | Jenis pergerakan stok |

| quantity | Numeric(12,2) | Jumlah perubahan stok |

| notes | Text | Catatan, opsional |

| created\_at | DateTime | Waktu pencatatan |



\### 2.5 Orders



Tabel `orders` digunakan untuk menyimpan data pesanan pelanggan restoran.



| Atribut | Tipe Data | Keterangan |

|---|---|---|

| id | Integer | Primary Key |

| customer\_name | String(150) | Nama pelanggan, opsional |

| order\_type | String(20) | DINE\_IN atau TAKEAWAY |

| table\_number | Integer | Nomor meja, opsional sesuai jenis pesanan |

| order\_status | String(30) | Status pesanan, default PENDING |

| total\_amount | Numeric(12,2) | Total harga pesanan |

| notes | Text | Catatan pesanan, opsional |

| created\_at | DateTime | Waktu pembuatan pesanan |



\### 2.6 Order Items



Tabel `order\_items` digunakan untuk menyimpan rincian menu yang terdapat dalam setiap pesanan.



| Atribut | Tipe Data | Keterangan |

|---|---|---|

| id | Integer | Primary Key |

| order\_id | Integer | Foreign Key ke orders.id |

| menu\_id | Integer | Foreign Key ke menus.id |

| quantity | Integer | Jumlah menu yang dipesan |

| unit\_price | Numeric(12,2) | Harga satuan menu |

| subtotal | Numeric(12,2) | Jumlah harga berdasarkan kuantitas |

| created\_at | DateTime | Waktu pembuatan data |



\### 2.7 Transactions



Tabel `transactions` digunakan untuk menyimpan informasi pembayaran pesanan pelanggan.



| Atribut | Tipe Data | Keterangan |

|---|---|---|

| id | Integer | Primary Key |

| order\_id | Integer | Foreign Key ke orders.id dan bersifat unik |

| amount | Numeric(12,2) | Jumlah pembayaran |

| payment\_method | String(50) | Metode pembayaran |

| payment\_status | String(30) | Status pembayaran, default PENDING |

| paid\_at | DateTime | Waktu pembayaran, opsional |

| created\_at | DateTime | Waktu pembuatan transaksi |



\### 2.8 Users



Tabel `users` digunakan untuk menyimpan informasi pengguna sistem.



| Atribut | Tipe Data | Keterangan |

|---|---|---|

| id | Integer | Primary Key |

| full\_name | String(150) | Nama lengkap pengguna |

| username | String(100) | Username, unik dan terindeks |

| email | String(150) | Email, unik dan terindeks |

| password\_hash | String(255) | Password yang telah di-hash |

| role | String(30) | Peran pengguna, default STAFF |

| is\_active | Boolean | Status aktif pengguna |

| created\_at | DateTime | Waktu pembuatan akun |



\### 2.9 Audit Logs



Tabel `audit\_logs` digunakan untuk menyimpan catatan aktivitas permintaan yang terjadi pada sistem.



| Atribut | Tipe Data | Keterangan |

|---|---|---|

| id | Integer | Primary Key |

| user\_id | Integer | Foreign Key ke users.id, boleh kosong |

| ip\_address | String(45) | Alamat IP pengguna |

| endpoint | String(255) | Endpoint yang diakses |

| method | String(10) | Metode HTTP |

| status\_code | Integer | Kode status respons |

| details | Text | Detail aktivitas, opsional |

| created\_at | DateTime | Waktu pencatatan aktivitas |



\## 3. Diagram Entity Relationship



Diagram berikut menggambarkan hubungan antarentitas dalam database AYMA RestoManage.



```mermaid

erDiagram

&#x20;   CATEGORIES ||--o{ MENUS : memiliki

&#x20;   INGREDIENTS ||--o{ INVENTORY\_MOVEMENTS : memiliki

&#x20;   ORDERS ||--o{ ORDER\_ITEMS : terdiri\_dari

&#x20;   MENUS ||--o{ ORDER\_ITEMS : digunakan

&#x20;   ORDERS ||--o| TRANSACTIONS : memiliki

&#x20;   USERS o|--o{ AUDIT\_LOGS : menghasilkan
4. Penjelasan Hubungan Antarentitas

4.1 Categories dengan Menus

Hubungan antara tabel categories dan menus adalah one-to-many (1:N). Satu kategori dapat memiliki banyak menu, sedangkan setiap menu terhubung dengan satu kategori melalui atribut category\_id.

4.2 Ingredients dengan Inventory Movements

Hubungan antara tabel ingredients dan inventory\_movements adalah one-to-many (1:N). Satu bahan baku dapat memiliki banyak catatan perubahan stok. Setiap catatan perubahan stok terhubung dengan satu bahan baku melalui atribut ingredient\_id.

4.3 Orders dengan Order Items

Hubungan antara tabel orders dan order\_items adalah one-to-many (1:N). Satu pesanan dapat memiliki beberapa rincian menu yang dipesan. Setiap rincian pesanan terhubung dengan satu pesanan melalui atribut order\_id.

4.4 Menus dengan Order Items

Hubungan antara tabel menus dan order\_items adalah one-to-many (1:N). Satu menu dapat muncul pada banyak rincian pesanan. Setiap rincian pesanan mengacu pada satu menu melalui atribut menu\_id.

4.5 Orders dengan Transactions

Hubungan antara tabel orders dan transactions adalah one-to-one (1:1) secara maksimum. Satu pesanan dapat memiliki paling banyak satu transaksi pembayaran. Hubungan tersebut dibatasi oleh atribut order\_id pada tabel transactions yang memiliki constraint unik.

4.6 Users dengan Audit Logs

Hubungan antara tabel users dan audit\_logs adalah one-to-many (1:N). Satu pengguna dapat menghasilkan banyak catatan aktivitas. Namun, atribut user\_id pada tabel audit\_logs bersifat nullable sehingga catatan aktivitas juga dapat tersimpan tanpa terhubung dengan pengguna tertentu.

5\. Primary Key dan Foreign Key

Primary Key (PK) digunakan untuk memberikan identitas unik pada setiap data dalam tabel. Pada database AYMA RestoManage, masing-masing tabel memiliki atribut id sebagai primary key.



Foreign Key (FK) digunakan untuk menghubungkan suatu tabel dengan tabel lainnya. Foreign key yang digunakan dalam database AYMA RestoManage adalah:

Tabel	Foreign Key	Referensi

menus	category\_id	categories.id

inventory\_movements	ingredient\_id	ingredients.id

order\_items	order\_id	orders.id

order\_items	menu\_id	menus.id

transactions	order\_id	orders.id

audit\_logs	user\_id	users.id

Penggunaan primary key dan foreign key membantu menjaga integritas data serta memastikan hubungan antartabel dapat dikelola secara terstruktur.

6\. Kesimpulan

Berdasarkan ERD yang telah dirancang, database AYMA RestoManage terdiri dari sembilan entitas utama, yaitu categories, menus, ingredients, inventory\_movements, orders, order\_items, transactions, users, dan audit\_logs. Setiap entitas memiliki atribut dan hubungan yang disesuaikan dengan kebutuhan pengelolaan restoran.



Perancangan database relasional ini mendukung pengelolaan menu, persediaan bahan baku, pesanan, transaksi pembayaran, serta pencatatan aktivitas sistem. Dengan adanya primary key dan foreign key, hubungan antarentitas dapat dikelola secara terstruktur sehingga membantu menjaga konsistensi dan integritas data pada aplikasi AYMA RestoManage.
