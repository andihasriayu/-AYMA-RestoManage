
# Dokumentasi Audit Log AYMA RestoManage

## 1. Tujuan
Audit Log digunakan untuk mencatat aktivitas request yang terjadi pada aplikasi AYMA RestoManage.

## 2. Struktur Data
Sistem menggunakan:
- namedtuple untuk LogEntry yang immutable.
- Counter untuk menghitung status HTTP.
- defaultdict(list) untuk mengelompokkan endpoint.
- set untuk menyimpan alamat IP unik.

## 3. Implementasi
Audit Log menggunakan MemoryLogTracker untuk pencatatan sementara dan PostgreSQL untuk menyimpan riwayat aktivitas secara permanen.

## 4. Middleware
AuditLogMiddleware mencatat alamat IP, endpoint, HTTP method, dan status code dari setiap request.

## 5. Pengujian
Pengujian dilakukan menggunakan Pytest untuk memastikan pencatatan log, frekuensi status, IP unik, pengelompokan endpoint, dan total request berjalan dengan benar.
