# Dokumentasi Audit Log AYMA RestoManage

## 1. Tujuan

Audit Log merupakan fitur yang digunakan untuk mencatat aktivitas request yang terjadi pada aplikasi AYMA RestoManage. Fitur ini membantu proses pemantauan aktivitas sistem melalui informasi alamat IP pengguna, endpoint yang diakses, HTTP method, dan status code dari setiap request.

Pencatatan dilakukan untuk menyediakan riwayat aktivitas serta informasi statistik yang dapat digunakan dalam pemantauan dan pemeriksaan aktivitas aplikasi.

## 2. Struktur Data

Implementasi Audit Log menggunakan beberapa struktur data Python dari modul `collections`, yaitu:

- **namedtuple:** Digunakan untuk membentuk struktur data `LogEntry` yang bersifat immutable. Struktur ini memiliki tiga atribut, yaitu `ip_address`, `endpoint`, dan `status_code`.

- **Counter:** Digunakan untuk menghitung frekuensi setiap HTTP status code yang tercatat.

- **defaultdict(list):** Digunakan untuk mengelompokkan endpoint berdasarkan status code.

- **set:** Digunakan untuk menyimpan alamat IP unik sehingga jumlah alamat IP yang mengakses aplikasi dapat diketahui.

Selain itu, sistem menggunakan abstract class `ILogTracker` sebagai antarmuka pencatatan log. Implementasi antarmuka tersebut dilakukan oleh kelas `MemoryLogTracker`.

## 3. Implementasi Audit Log

Audit Log menerapkan dua mekanisme penyimpanan, yaitu penyimpanan sementara di memori dan penyimpanan permanen menggunakan PostgreSQL.

### 3.1 MemoryLogTracker

Kelas `MemoryLogTracker` mengimplementasikan interface `ILogTracker` dan memiliki beberapa komponen:

- `history` untuk menyimpan riwayat aktivitas dalam memori.

- `status_counter` untuk menghitung jumlah request berdasarkan status code.

- `endpoints_by_status` untuk mengelompokkan endpoint berdasarkan status code.

- `unique_ips` untuk menyimpan alamat IP yang berbeda.

Kelas ini menyediakan method `record_log()` untuk mencatat aktivitas, `get_frequency_by_status()` untuk memperoleh frekuensi status code, dan `get_summary()` untuk menghasilkan ringkasan aktivitas.

### 3.2 Penyimpanan PostgreSQL

Pencatatan aktivitas diteruskan melalui fungsi `record_activity()` pada `audit_log_service.py`. Fungsi tersebut mencatat aktivitas ke `MemoryLogTracker`, kemudian meneruskan data ke `audit_log_repository.py`.

Repository menggunakan SQLAlchemy ORM untuk membuat data Audit Log pada tabel `audit_logs`.

Informasi yang disimpan meliputi:

- `user_id`, yang saat ini diisi `None`.

- `ip_address`.

- `endpoint`.

- `method`.

- `status_code`.

- `details`, yang saat ini berisi nilai `Request activity`.

Fungsi `get_all_audit_logs()` digunakan untuk mengambil seluruh riwayat aktivitas dari database berdasarkan urutan ID terbaru.

## 4. Integrasi Middleware

Pencatatan aktivitas diintegrasikan ke dalam aplikasi FastAPI melalui kelas `AuditLogMiddleware`.

Middleware menggunakan `BaseHTTPMiddleware` dari Starlette dan menjalankan proses berikut:

1\. Mengambil alamat IP klien dari request.

2\. Mengambil endpoint melalui URL path.

3\. Mengambil HTTP method yang digunakan.

4\. Meneruskan request ke proses aplikasi.

5\. Mengambil status code dari response.

6\. Jika terjadi exception yang tidak tertangani, status code dicatat sebagai 500.

7\. Membuat sesi database untuk menyimpan aktivitas melalui fungsi `record_activity()`.

8\. Menutup sesi database setelah proses pencatatan selesai.

Dengan integrasi tersebut, aktivitas request dapat dicatat secara otomatis tanpa harus menambahkan proses pencatatan secara manual pada setiap endpoint.

## 5. Ringkasan dan Riwayat Aktivitas

Sistem menyediakan ringkasan aktivitas melalui method `get_summary()` pada `MemoryLogTracker`. Informasi yang dihasilkan mencakup:

- Total request yang tercatat.

- Frekuensi setiap status code.

- Pengelompokan endpoint berdasarkan status code.

- Jumlah alamat IP unik.

- Daftar alamat IP unik.

- Riwayat aktivitas yang tersimpan dalam memori.

Sementara itu, riwayat aktivitas permanen dapat diperoleh melalui repository database menggunakan fungsi `get_all_audit_logs()`.

## 6. Pengujian

Pengujian Audit Log dilakukan menggunakan Pytest untuk memastikan komponen pencatatan aktivitas berjalan sesuai fungsinya.

Aspek pengujian meliputi:

- Pembuatan dan pencatatan objek `LogEntry`.

- Pencatatan aktivitas menggunakan `MemoryLogTracker`.

- Penghitungan frekuensi HTTP status code menggunakan `Counter`.

- Pengelompokan endpoint menggunakan `defaultdict(list)`.

- Penghitungan alamat IP unik menggunakan `set`.

- Penghitungan total request dan penyajian riwayat aktivitas.

- Integrasi pencatatan aktivitas dengan penyimpanan database.

## 7. Kesimpulan

Implementasi Audit Log pada AYMA RestoManage menggunakan struktur data Python, konsep abstract class, middleware FastAPI, serta SQLAlchemy ORM untuk mendukung pencatatan dan pemantauan aktivitas request. Penggunaan penyimpanan memori dan PostgreSQL memungkinkan sistem menyediakan ringkasan aktivitas sekaligus menyimpan riwayat request secara permanen. Fitur ini menjadi salah satu komponen pendukung observabilitas dan pengelolaan aktivitas sistem restoran.
