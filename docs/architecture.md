# Dokumentasi Arsitektur Sistem AYMA RestoManage

## 1. Gambaran Umum Arsitektur

AYMA RestoManage menggunakan pendekatan Layered Architecture atau arsitektur berlapis pada bagian backend. Arsitektur ini memisahkan komponen aplikasi berdasarkan tanggung jawabnya sehingga proses penerimaan request, pengolahan aturan bisnis, dan pengelolaan database tidak tercampur dalam satu bagian.

Backend dikembangkan menggunakan Python dan FastAPI, sedangkan pengelolaan database menggunakan PostgreSQL dengan bantuan SQLAlchemy ORM. Pemisahan komponen diterapkan melalui tiga lapisan utama, yaitu Presentation, Business Logic, dan Data Access.

Selain tiga lapisan utama tersebut, sistem memiliki komponen pendukung berupa Models, Schemas, Interfaces, Exceptions, Services, dan Utils.

## 2. Struktur Arsitektur

Struktur direktori utama backend AYMA RestoManage adalah sebagai berikut:

```text
backend/app/
|
|-- presentation/
|   |-- ai_evaluator_router.py
|   |-- audit_log_middleware.py
|   |-- audit_log_router.py
|   |-- category_router.py
|   |-- error_handlers.py
|   |-- ingredient_router.py
|   |-- inventory_movement_router.py
|   |-- menu_router.py
|   |-- order_router.py
|   |-- transaction_router.py
|
|-- business_logic/
|   |-- category_service.py
|   |-- menu_service.py
|   |-- ingredient_service.py
|   |-- inventory_movement_service.py
|   |-- order_service.py
|   |-- transaction_service.py
|   |-- audit_log_service.py
|   |-- audit_log_tracker.py
|   |-- ai_evaluator_service.py
|   |-- retry_review_service.py
|
|-- data_access/
|   |-- category_repository.py
|   |-- menu_repository.py
|   |-- ingredient_repository.py
|   |-- inventory_movement_repository.py
|   |-- order_repository.py
|   |-- order_item_repository.py
|   |-- transaction_repository.py
|   |-- audit_log_repository.py
|
|-- models/
|-- schemas/
|-- interfaces/
|-- exceptions/
|-- services/
|-- utils/
|-- config.py
|-- database.py
|-- main.py

## 3. Lapisan Arsitektur

### 3.1 Presentation Layer

Presentation merupakan lapisan yang bertanggung jawab menerima request dari pengguna dan memberikan response melalui REST API.

Lapisan ini menggunakan FastAPI dan memiliki beberapa router untuk mengelola fitur aplikasi, antara lain:

- `category_router.py` untuk pengelolaan kategori.
- `menu_router.py` untuk pengelolaan menu.
- `ingredient_router.py` untuk pengelolaan bahan baku.
- `inventory_movement_router.py` untuk pengelolaan pergerakan persediaan.
- `order_router.py` untuk pengelolaan pesanan.
- `transaction_router.py` untuk pengelolaan transaksi.
- `audit_log_router.py` untuk aktivitas Audit Log.
- `ai_evaluator_router.py` untuk layanan evaluasi AI.

Lapisan ini juga memiliki `AuditLogMiddleware` untuk mencatat aktivitas request dan `error_handlers.py` untuk menangani berbagai jenis exception.

### 3.2 Business Logic Layer

Business Logic merupakan lapisan yang bertanggung jawab menjalankan aturan dan proses bisnis aplikasi.

Lapisan ini menangani validasi dan pengolahan data sebelum diteruskan ke repository.

Contoh implementasi terdapat pada `menu_service.py`, yang memiliki aturan bisnis berupa:

1. Nama menu minimal terdiri dari tiga karakter.
2. Harga menu harus lebih dari nol.
3. Kategori yang dipilih harus tersedia.
4. Nama menu tidak boleh sama dengan menu lain.
5. Menu yang akan diperbarui atau dihapus harus tersedia.

Lapisan ini juga menangani proses pengelolaan bahan baku, persediaan, pesanan, transaksi, Audit Log, AI Evaluator, serta mekanisme retry dan fallback.

### 3.3 Data Access Layer

Data Access merupakan lapisan yang bertanggung jawab menjalankan operasi terhadap database.

Lapisan ini menggunakan SQLAlchemy ORM untuk melakukan operasi CRUD pada PostgreSQL.

Contoh implementasi terdapat pada `menu_repository.py`, yang menyediakan fungsi:

- `get_all_menus()` untuk mengambil seluruh data menu.
- `get_menu_by_id()` untuk mengambil menu berdasarkan ID.
- `create_menu()` untuk menambahkan menu.
- `update_menu()` untuk memperbarui menu.
- `delete_menu()` untuk menghapus menu.

Dengan adanya repository, proses akses database dipisahkan dari proses penerapan aturan bisnis.

## 4. Komponen Pendukung

### 4.1 Models

Direktori `models` berisi representasi entitas database yang digunakan aplikasi, seperti Menu, Category, Ingredient, Order, OrderItem, Transaction, dan AuditLog.

### 4.2 Schemas

Direktori `schemas` berisi struktur data menggunakan Pydantic yang digunakan untuk validasi input dan pembentukan response API.

Contohnya adalah `MenuCreate`, `MenuUpdate`, dan `MenuResponse`.

### 4.3 Interfaces

Direktori `interfaces` digunakan untuk mendefinisikan kontrak atau antarmuka yang dapat diimplementasikan oleh komponen lain.

Contoh penerapannya terdapat pada `IAIEvaluator` dan `IReviewService` yang digunakan dalam layanan evaluasi AI dan ulasan pelanggan.

### 4.4 Exceptions

Direktori `exceptions` berisi exception khusus untuk menangani kesalahan yang berkaitan dengan aturan bisnis maupun kondisi sumber daya yang tidak ditemukan.

### 4.5 Configuration dan Database

File `config.py` digunakan untuk mengelola konfigurasi aplikasi dan environment variable.

File `database.py` mengatur koneksi PostgreSQL melalui SQLAlchemy, membuat `engine`, `SessionLocal`, `Base`, dan dependency `get_db()`.

## 5. Diagram Arsitektur Sistem

Diagram berikut menggambarkan hubungan antara pengguna, tiga lapisan utama backend, database, dan komponen pendukung.

```mermaid
flowchart TD
    U["Pengguna / Client"]
    API["FastAPI Application"]

    subgraph P["Presentation Layer"]
        R["API Routers"]
        M["Audit Log Middleware"]
        E["Error Handlers"]
    end

    subgraph B["Business Logic Layer"]
        S["Business Services"]
        V["Business Rules dan Validation"]
        I["Interfaces"]
    end

    subgraph D["Data Access Layer"]
        REP["Repositories"]
        ORM["SQLAlchemy ORM"]
    end

    DB[("PostgreSQL Database")]

    U --> API
    API --> M
    M --> R
    R --> S
    S --> V
    S --> REP
    S --> I
    REP --> ORM
    ORM --> DB
    DB --> ORM
    ORM --> REP
    REP --> S
    S --> R
    R --> API
    API --> U
    R -.-> E


6. Alur Kerja Sistem
Secara umum, proses kerja sistem dimulai ketika pengguna mengirimkan request melalui REST API. Request diterima oleh FastAPI dan diproses melalui router yang sesuai dengan fitur yang diminta.

Router meneruskan data ke Business Logic Layer untuk menjalankan validasi serta aturan bisnis. Apabila proses memerlukan akses database, Business Logic akan menggunakan fungsi yang tersedia pada Data Access Layer.

Repository kemudian menjalankan operasi database menggunakan SQLAlchemy ORM. Hasil operasi dikembalikan ke Business Logic, kemudian diteruskan ke router untuk menghasilkan response kepada pengguna.

Pada proses tersebut, Audit Log Middleware membantu mencatat aktivitas request, sedangkan error handler menangani kesalahan agar response aplikasi dapat diberikan sesuai jenis exception yang terjadi.
7. Contoh Penerapan Arsitektur pada Pengelolaan Menu
Pengelolaan menu merupakan salah satu contoh penerapan Layered Architecture pada AYMA RestoManage.

Alurnya dimulai dari menu_router.py ketika pengguna mengirimkan request untuk menambahkan menu. Data yang diterima menggunakan schema MenuCreate, kemudian diteruskan ke fungsi create_menu() pada menu_service.py.

Pada lapisan Business Logic, sistem memeriksa nama menu, harga, kategori, dan kemungkinan duplikasi nama. Apabila data valid, proses diteruskan ke menu_repository.py.

Repository membuat objek Menu menggunakan SQLAlchemy, menyimpannya ke PostgreSQL, dan mengembalikan hasilnya kepada service. Hasil tersebut kemudian dikirimkan kembali sebagai response API.
8. Penerapan Prinsip SOLID
Penerapan prinsip SOLID pada AYMA RestoManage bertujuan untuk menghasilkan struktur kode yang modular, terorganisasi, dan mudah dikembangkan. Prinsip ini diterapkan melalui pemisahan tanggung jawab setiap komponen, penggunaan interface, serta penerapan Dependency Injection pada layanan evaluasi ulasan pelanggan.
8.1 Single Responsibility Principle (SRP)
Setiap komponen memiliki tanggung jawab yang berbeda sesuai fungsinya. Router bertanggung jawab menangani request dan response, service menjalankan aturan bisnis, sedangkan repository menangani operasi database. Contohnya, menu_service.py menangani validasi dan aturan bisnis menu, sementara menu_repository.py bertanggung jawab terhadap operasi CRUD pada database.
8.2 Open/Closed Principle (OCP)
Prinsip Open/Closed diterapkan melalui penggunaan interface IReviewService yang memungkinkan adanya beberapa implementasi layanan evaluasi tanpa mengubah kontrak utama. Contohnya adalah PrimaryReviewService sebagai layanan utama dan FallbackReviewService sebagai layanan cadangan. Dengan pendekatan tersebut, implementasi layanan baru dapat ditambahkan dengan tetap mengikuti interface yang telah ditentukan.
8.3 Liskov Substitution Principle (LSP)
Prinsip Liskov Substitution diterapkan melalui implementasi interface IReviewService oleh PrimaryReviewService dan FallbackReviewService. Kedua class menyediakan metode evaluate() dengan parameter dan tipe hasil yang sesuai dengan kontrak interface, sehingga keduanya dapat digunakan sebagai layanan evaluasi dalam mekanisme retry dan fallback.
8.4 Interface Segregation Principle (ISP)
Prinsip Interface Segregation diterapkan melalui pemisahan interface berdasarkan kebutuhan layanan. IAIEvaluator digunakan sebagai kontrak untuk evaluator AI, sedangkan IReviewService digunakan sebagai kontrak untuk layanan evaluasi ulasan pelanggan. Pemisahan ini membuat setiap interface memiliki tanggung jawab yang lebih terarah.
8.5 Dependency Inversion Principle (DIP)
Prinsip Dependency Inversion diterapkan melalui penggunaan interface sebagai abstraksi dalam hubungan antarkomponen. Contohnya terdapat pada AIEvaluatorService yang menerima IAIEvaluator melalui constructor, sehingga tidak bergantung langsung pada satu implementasi evaluator tertentu. Penerapan lainnya terdapat pada RetryReviewService yang menerima IReviewService untuk layanan utama dan layanan cadangan melalui constructor. Pendekatan ini membuat implementasi layanan lebih fleksibel dan dapat diganti sesuai kebutuhan.
9. Kesimpulan
Arsitektur AYMA RestoManage menerapkan pendekatan Layered Architecture dengan memisahkan proses penerimaan request, pengolahan aturan bisnis, dan akses database. Pemisahan tersebut membantu menjaga keteraturan struktur kode, mempermudah pemeliharaan, serta mendukung pengembangan fitur baru.

Penggunaan FastAPI, Pydantic, SQLAlchemy ORM, PostgreSQL, dan komponen pendukung lainnya memungkinkan setiap bagian aplikasi menjalankan tanggung jawabnya secara lebih terstruktur. Arsitektur ini menjadi dasar pengembangan sistem manajemen restoran yang modular dan mudah dikembangkan.