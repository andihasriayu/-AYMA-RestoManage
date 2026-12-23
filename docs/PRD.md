# PROJECT REQUIREMENT DOCUMENT (PRD)
# AYMA RestoManage

## 1. Informasi Proyek

| Komponen | Keterangan |
|---|---|
| Nama Aplikasi | AYMA RestoManage |
| Jenis Aplikasi | Sistem Manajemen Restoran |
| Platform | Web Application |
| Backend | Python, FastAPI |
| Frontend | Web Interface |
| Database | PostgreSQL |
| Komunikasi Real-Time | WebSocket |
| Evaluasi AI | Mock AI Evaluator |
| Metode Pengembangan | Modular Architecture |

## 2. Latar Belakang

Perkembangan teknologi informasi mendorong berbagai bidang usaha untuk memanfaatkan sistem digital dalam menjalankan kegiatan operasional. Salah satunya adalah usaha restoran yang memiliki berbagai aktivitas, seperti pengelolaan menu, pencatatan pesanan pelanggan, pengelolaan persediaan bahan baku, dan transaksi pembayaran.

Pengelolaan aktivitas tersebut secara manual dapat menyebabkan kesulitan dalam pencatatan data, pemantauan persediaan, pengelolaan pesanan, serta penyusunan laporan transaksi. Oleh karena itu, diperlukan sebuah sistem terintegrasi yang dapat membantu proses operasional restoran agar lebih terorganisasi.

AYMA RestoManage dikembangkan sebagai aplikasi manajemen restoran berbasis web yang mengintegrasikan REST API, database PostgreSQL, layanan evaluasi ulasan pelanggan berbasis simulasi AI, serta komunikasi real-time menggunakan WebSocket. Aplikasi ini juga menerapkan strategi rendering CSR dan SSR untuk mempelajari perbedaan proses penyajian halaman web.

## 3. Permasalahan

Permasalahan yang menjadi dasar pengembangan AYMA RestoManage adalah:

1. Pengelolaan data menu restoran membutuhkan pencatatan yang terorganisasi.
2. Pencatatan pesanan pelanggan perlu dilakukan secara sistematis agar informasi pesanan mudah dikelola.
3. Pengelolaan persediaan bahan baku membutuhkan pemantauan jumlah stok dan riwayat pergerakannya.
4. Pencatatan transaksi pembayaran perlu terhubung dengan data pesanan.
5. Riwayat aktivitas sistem perlu dicatat untuk membantu pemantauan operasional.
6. Evaluasi ulasan pelanggan membutuhkan mekanisme pemrosesan yang terstruktur.
7. Informasi operasional membutuhkan mekanisme komunikasi real-time agar pembaruan dapat diterima tanpa memuat ulang halaman.

## 4. Tujuan Pengembangan

Pengembangan AYMA RestoManage memiliki tujuan sebagai berikut:

1. Mengembangkan aplikasi manajemen restoran berbasis web.
2. Mempermudah pengelolaan data kategori dan menu restoran.
3. Membantu pencatatan dan pengelolaan pesanan pelanggan.
4. Mengelola persediaan bahan baku beserta riwayat pergerakan stok.
5. Mengintegrasikan proses transaksi pembayaran dengan data pesanan.
6. Menerapkan pencatatan aktivitas sistem melalui audit logging.
7. Mengimplementasikan layanan evaluasi ulasan pelanggan berbasis simulasi AI.
8. Menerapkan mekanisme retry dan fallback untuk meningkatkan ketahanan layanan.
9. Mengimplementasikan komunikasi real-time menggunakan WebSocket.
10. Menerapkan dan membandingkan strategi Client-Side Rendering (CSR) dan Server-Side Rendering (SSR).

## 5. Target Pengguna

Target pengguna aplikasi AYMA RestoManage meliputi:

### 5.1 Petugas Restoran

Petugas restoran merupakan pengguna yang menjalankan kegiatan operasional, seperti mengelola menu, mencatat pesanan, memantau persediaan bahan baku, dan memproses transaksi pembayaran sesuai hak akses yang diberikan.

### 5.2 Pengelola Restoran

Pengelola restoran merupakan pihak yang membutuhkan informasi mengenai data operasional, persediaan bahan baku, transaksi, serta riwayat aktivitas sistem untuk membantu pemantauan kegiatan restoran.

## 6. Functional Requirements

Functional Requirements menjelaskan fungsi-fungsi yang harus disediakan oleh aplikasi.

| Kode | Kebutuhan Fungsional | Deskripsi |
|---|---|---|
| FR-01 | Pengelolaan Kategori | Sistem menyediakan pengelolaan data kategori menu. |
| FR-02 | Pengelolaan Menu | Sistem menyediakan fungsi tambah, lihat, ubah, dan hapus data menu. |
| FR-03 | Pengelolaan Bahan Baku | Sistem menyediakan pengelolaan data bahan baku dan jumlah stok. |
| FR-04 | Pergerakan Persediaan | Sistem mencatat pergerakan stok bahan baku. |
| FR-05 | Pengelolaan Pesanan | Sistem menyediakan pencatatan, pembacaan, dan pembaruan pesanan pelanggan. |
| FR-06 | Detail Pesanan | Sistem menyimpan detail item, jumlah, harga, dan subtotal pesanan. |
| FR-07 | Transaksi Pembayaran | Sistem memproses pembayaran menggunakan strategi pembayaran yang tersedia. |
| FR-08 | Audit Logging | Sistem mencatat aktivitas permintaan dan menyimpan riwayat audit ke database. |
| FR-09 | AI Evaluator | Sistem menyediakan evaluasi ulasan pelanggan menggunakan Mock AI Evaluator. |
| FR-10 | Retry dan Fallback | Sistem menyediakan percobaan ulang dan layanan alternatif ketika proses evaluasi mengalami kegagalan tertentu. |
| FR-11 | Logging Retry | Sistem mencatat proses percobaan ulang dalam format JSON. |
| FR-12 | WebSocket | Sistem menyediakan komunikasi real-time untuk pembaruan informasi operasional. |
| FR-13 | CSR | Sistem menyediakan halaman yang mengambil data melalui JavaScript pada browser. |
| FR-14 | SSR | Sistem menyediakan halaman yang menyajikan data melalui proses rendering di server. |

## 7. Non-Functional Requirements

### 7.1 Performance

Sistem diharapkan dapat memproses permintaan pengguna secara efisien dan menyajikan informasi dengan waktu respons yang wajar. Performa halaman CSR dan SSR dievaluasi menggunakan Google Lighthouse.

### 7.2 Security

Sistem memperhatikan keamanan aplikasi melalui:

- Validasi input pada backend.
- Penggunaan ORM untuk interaksi database.
- Pengelolaan konfigurasi rahasia melalui environment variable.
- Pengaturan CORS sesuai kebutuhan aplikasi.
- Penanganan error tanpa membocorkan informasi sensitif.
- Perlindungan informasi sensitif dalam pencatatan log.
- Password hashing apabila menggunakan autentikasi.

### 7.3 Reliability

Sistem menerapkan mekanisme retry dan fallback pada layanan evaluasi ulasan untuk menangani kegagalan yang dapat dicoba ulang. Sistem juga menyediakan pencatatan percobaan layanan.

### 7.4 Maintainability

Sistem menggunakan arsitektur modular dengan pemisahan tanggung jawab antara presentation, business logic, data access, models, schemas, dan services agar kode lebih mudah dipelihara dan dikembangkan.

### 7.5 Scalability

Struktur aplikasi dirancang secara modular agar penambahan fungsi dan pengembangan layanan dapat dilakukan tanpa harus mengubah keseluruhan sistem.

### 7.6 Usability

Antarmuka aplikasi diharapkan mudah dipahami dan digunakan untuk mendukung kegiatan operasional restoran.

## 8. Ruang Lingkup Sistem

Ruang lingkup pengembangan AYMA RestoManage meliputi:

1. Pengelolaan Menu: Mengelola data kategori dan menu restoran.
2. Pengelolaan Pesanan: Mencatat dan mengelola pesanan pelanggan beserta detail item pesanan.
3. Pengelolaan Persediaan Bahan Baku: Mengelola data bahan baku, jumlah stok, dan pergerakan persediaan.
4. Pengelolaan Transaksi: Memproses dan mencatat transaksi pembayaran.
5. Integrasi REST API dan Database: Menggunakan FastAPI, Pydantic, dan PostgreSQL untuk pengelolaan data.
6. Integrasi AI Evaluator: Menggunakan Mock AI Evaluator untuk melakukan simulasi evaluasi ulasan pelanggan.
7. Mekanisme Retry dan Fallback: Menangani kegagalan layanan evaluasi melalui percobaan ulang dan layanan alternatif.
8. Audit Logging: Mencatat aktivitas sistem dan menyimpan riwayatnya.
9. Komunikasi Real-Time: Menggunakan WebSocket untuk menyampaikan pembaruan informasi operasional.
10. Strategi Rendering: Mengimplementasikan CSR dan SSR pada antarmuka web.
11. Pengujian dan Evaluasi: Melakukan pengujian otomatis serta evaluasi performa aplikasi.

## 9. Batasan Sistem

Batasan pengembangan AYMA RestoManage adalah sebagai berikut:

1. Aplikasi dikembangkan dengan fokus pada pengelolaan operasional restoran.
2. Layanan AI Evaluator menggunakan Mock AI Evaluator berbasis simulasi, bukan integrasi model AI eksternal secara langsung.
3. Mekanisme retry dan fallback diterapkan pada layanan evaluasi ulasan sesuai implementasi aplikasi.
4. Komunikasi real-time menggunakan WebSocket untuk kebutuhan pemantauan informasi operasional.
5. Strategi rendering yang menjadi fokus implementasi adalah Client-Side Rendering (CSR) dan Server-Side Rendering (SSR).
6. Pengujian performa dilakukan menggunakan Google Lighthouse sesuai ketentuan tugas.
7. Fitur aplikasi dibatasi pada ruang lingkup yang telah ditentukan dalam proyek AYMA RestoManage.

## 10. Penutup

Project Requirement Document ini menjadi acuan kebutuhan dan ruang lingkup pengembangan AYMA RestoManage. Seluruh fungsi yang direncanakan menjadi dasar dalam proses perancangan, implementasi, pengujian, dan dokumentasi sistem. Dengan adanya dokumen ini, pengembangan aplikasi diharapkan berjalan secara terarah dan sesuai dengan kebutuhan proyek Tugas Final Pemrograman Lanjut.