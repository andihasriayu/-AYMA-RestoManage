\# Use Case Diagram AYMA RestoManage



\## 1. Gambaran Umum



Use Case Diagram merupakan diagram yang menggambarkan interaksi antara aktor dengan fungsi-fungsi yang tersedia dalam suatu sistem. Pada aplikasi AYMA RestoManage, Use Case Diagram digunakan untuk menjelaskan aktivitas pengguna dalam mengelola operasional restoran melalui sistem.



Aplikasi AYMA RestoManage menyediakan berbagai fungsi pengelolaan, meliputi kategori menu, menu makanan dan minuman, bahan baku, persediaan, pesanan pelanggan, transaksi pembayaran, audit log, serta evaluasi ulasan pelanggan menggunakan AI Evaluator.



\## 2. Identifikasi Aktor



Aktor utama dalam sistem AYMA RestoManage adalah Petugas Restoran.



| Aktor | Deskripsi |

|---|---|

| Petugas Restoran | Pengguna yang berinteraksi dengan sistem untuk mengelola data restoran, pesanan, persediaan, transaksi, serta melihat informasi aktivitas sistem. |



Petugas Restoran berinteraksi dengan aplikasi melalui endpoint REST API yang disediakan oleh backend FastAPI.



\## 3. Identifikasi Use Case



Berikut merupakan fungsi-fungsi yang dapat dilakukan oleh aktor berdasarkan implementasi router aplikasi.



| No. | Use Case | Deskripsi |

|---|---|---|

| 1 | Melihat Kategori | Menampilkan seluruh kategori menu. |

| 2 | Melihat Detail Kategori | Menampilkan kategori berdasarkan ID. |

| 3 | Menambah Kategori | Menambahkan kategori baru. |

| 4 | Mengubah Kategori | Memperbarui informasi kategori. |

| 5 | Menghapus Kategori | Menghapus data kategori. |

| 6 | Melihat Menu | Menampilkan seluruh menu restoran. |

| 7 | Melihat Detail Menu | Menampilkan menu berdasarkan ID. |

| 8 | Menambah Menu | Menambahkan menu baru. |

| 9 | Mengubah Menu | Memperbarui informasi menu. |

| 10 | Menghapus Menu | Menghapus data menu. |

| 11 | Melihat Bahan Baku | Menampilkan seluruh data bahan baku. |

| 12 | Melihat Detail Bahan Baku | Menampilkan bahan baku berdasarkan ID. |

| 13 | Menambah Bahan Baku | Menambahkan data bahan baku. |

| 14 | Mengubah Bahan Baku | Memperbarui informasi bahan baku. |

| 15 | Menghapus Bahan Baku | Menghapus data bahan baku. |

| 16 | Melihat Pergerakan Stok | Menampilkan riwayat perubahan persediaan. |

| 17 | Melihat Detail Pergerakan Stok | Menampilkan data pergerakan stok berdasarkan ID. |

| 18 | Mencatat Pergerakan Stok | Mencatat penambahan atau pengurangan stok bahan baku. |

| 19 | Melihat Pesanan | Menampilkan seluruh pesanan pelanggan. |

| 20 | Melihat Detail Pesanan | Menampilkan pesanan berdasarkan ID. |

| 21 | Membuat Pesanan | Membuat pesanan beserta rincian menu yang dipesan. |

| 22 | Melihat Rincian Pesanan | Menampilkan daftar menu dalam suatu pesanan. |

| 23 | Mengubah Status Pesanan | Memperbarui status pesanan pelanggan. |

| 24 | Melihat Transaksi | Menampilkan seluruh transaksi pembayaran. |

| 25 | Melihat Detail Transaksi | Menampilkan transaksi berdasarkan ID. |

| 26 | Mencatat Transaksi | Mencatat pembayaran berdasarkan pesanan dan metode pembayaran. |

| 27 | Melihat Ringkasan Audit Log | Menampilkan ringkasan aktivitas permintaan sistem. |

| 28 | Melihat Riwayat Audit Log | Menampilkan riwayat aktivitas sistem. |

| 29 | Mengevaluasi Ulasan | Melakukan evaluasi ulasan pelanggan menggunakan AI Evaluator. |

| 30 | Mengevaluasi Ulasan dengan Retry dan Fallback | Melakukan evaluasi ulasan dengan mekanisme percobaan ulang dan layanan alternatif ketika terjadi kegagalan. |



\## 4. Diagram Use Case



Diagram berikut menggambarkan interaksi Petugas Restoran dengan fungsi utama yang tersedia pada aplikasi AYMA RestoManage.



```mermaid

flowchart LR

&#x20;   A\["👤 Petugas Restoran"]



&#x20;   subgraph S\["Sistem AYMA RestoManage"]

&#x20;       UC1(\["Mengelola Kategori Menu"])

&#x20;       UC2(\["Mengelola Menu"])

&#x20;       UC3(\["Mengelola Bahan Baku"])

&#x20;       UC4(\["Mengelola Persediaan"])

&#x20;       UC5(\["Mengelola Pesanan"])

&#x20;       UC6(\["Mengelola Transaksi"])

&#x20;       UC7(\["Melihat Audit Log"])

&#x20;       UC8(\["Mengevaluasi Ulasan Pelanggan"])

&#x20;       UC9(\["Mengevaluasi Ulasan dengan Retry dan Fallback"])

&#x20;   end



&#x20;   A --- UC1

&#x20;   A --- UC2

&#x20;   A --- UC3

&#x20;   A --- UC4

&#x20;   A --- UC5

&#x20;   A --- UC6

&#x20;   A --- UC7

&#x20;   A --- UC8

&#x20;   A --- UC9

```



\## 5. Penjelasan Use Case



\### 5.1 Mengelola Kategori Menu



Petugas Restoran dapat melihat seluruh kategori, melihat detail kategori berdasarkan ID, menambahkan kategori baru, memperbarui informasi kategori, dan menghapus kategori yang sudah tidak diperlukan. Pengelolaan kategori dilakukan melalui endpoint `/categories`.



\### 5.2 Mengelola Menu



Petugas Restoran dapat melihat daftar menu, melihat detail menu, menambahkan menu baru, memperbarui informasi menu, dan menghapus menu. Data menu terhubung dengan kategori melalui relasi database. Pengelolaan menu dilakukan melalui endpoint `/menus`.



\### 5.3 Mengelola Bahan Baku



Petugas Restoran dapat melihat daftar bahan baku, melihat detail bahan baku, menambahkan bahan baku baru, memperbarui informasi bahan baku, dan menghapus data bahan baku. Pengelolaan dilakukan melalui endpoint `/ingredients`.



\### 5.4 Mengelola Persediaan



Petugas Restoran dapat melihat riwayat pergerakan stok, melihat detail pergerakan stok, serta mencatat perubahan persediaan bahan baku. Aktivitas ini dilakukan melalui endpoint `/inventory-movements`.



\### 5.5 Mengelola Pesanan



Petugas Restoran dapat melihat seluruh pesanan, melihat detail pesanan, membuat pesanan beserta rincian menu, melihat rincian menu pada pesanan, serta memperbarui status pesanan. Pengelolaan pesanan dilakukan melalui endpoint `/orders`.



\### 5.6 Mengelola Transaksi



Petugas Restoran dapat melihat daftar transaksi, melihat detail transaksi, dan mencatat pembayaran berdasarkan pesanan serta metode pembayaran. Pengelolaan transaksi dilakukan melalui endpoint `/transactions`.



\### 5.7 Melihat Audit Log



Petugas Restoran dapat melihat ringkasan aktivitas sistem dan riwayat permintaan yang tercatat. Informasi tersebut digunakan untuk membantu pemantauan aktivitas aplikasi. Fungsi audit log tersedia melalui endpoint `/audit-logs`.



\### 5.8 Mengevaluasi Ulasan Pelanggan



Petugas Restoran dapat mengirimkan ulasan pelanggan untuk dievaluasi menggunakan layanan AI Evaluator. Sistem menyediakan endpoint `/reviews/evaluate` untuk menjalankan evaluasi ulasan.



\### 5.9 Mengevaluasi Ulasan dengan Retry dan Fallback



Petugas Restoran dapat menggunakan layanan evaluasi ulasan dengan mekanisme retry dan fallback melalui endpoint `/reviews/evaluate-with-retry`. Mekanisme ini memungkinkan sistem mencoba kembali proses evaluasi ketika terjadi kegagalan tertentu dan menggunakan layanan alternatif apabila diperlukan.



\## 6. Kesimpulan



Berdasarkan Use Case Diagram yang telah dibuat, aplikasi AYMA RestoManage memiliki fungsi utama yang mendukung pengelolaan operasional restoran secara terstruktur. Petugas Restoran dapat berinteraksi dengan sistem untuk mengelola kategori, menu, bahan baku, persediaan, pesanan, transaksi, audit log, serta evaluasi ulasan pelanggan.



Use Case Diagram ini memberikan gambaran mengenai ruang lingkup fungsi aplikasi berdasarkan endpoint yang telah diimplementasikan pada backend FastAPI. Dengan adanya diagram ini, hubungan antara aktor dan fungsi sistem dapat dipahami dengan lebih jelas sehingga dapat menjadi salah satu dokumentasi pendukung pengembangan aplikasi AYMA RestoManage.
