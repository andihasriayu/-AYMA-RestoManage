
# Class Diagram — AYMA RestoManage

## 1. Deskripsi

Class Diagram AYMA RestoManage menggambarkan struktur kelas pada sistem manajemen restoran, meliputi model database, interface, abstract class, implementasi layanan bisnis, serta hubungan antarkelas.

Diagram disusun berdasarkan implementasi kode pada folder `backend/app/models` dan `backend/app/business_logic`.

## 2. Class Diagram

```mermaid
classDiagram
direction TB

namespace DatabaseModels {
    class Category {
        +int id
        +str name
        +str description
        +datetime created_at
        +menus
    }

    class Menu {
        +int id
        +int category_id
        +str name
        +str description
        +Decimal price
        +bool is_available
        +datetime created_at
        +category
    }

    class Ingredient {
        +int id
        +str name
        +str unit
        +Decimal stock_quantity
        +Decimal minimum_stock
        +datetime created_at
        +inventory_movements
    }

    class InventoryMovement {
        +int id
        +int ingredient_id
        +str movement_type
        +Decimal quantity
        +str notes
        +datetime created_at
        +ingredient
    }

    class Order {
        +int id
        +str customer_name
        +str order_type
        +int table_number
        +str order_status
        +Decimal total_amount
        +str notes
        +datetime created_at
        +items
        +transaction
    }

    class OrderItem {
        +int id
        +int order_id
        +int menu_id
        +int quantity
        +Decimal unit_price
        +Decimal subtotal
        +datetime created_at
        +order
        +menu
    }

    class Transaction {
        +int id
        +int order_id
        +Decimal amount
        +str payment_method
        +str payment_status
        +datetime paid_at
        +datetime created_at
        +order
    }

    class User {
        +int id
        +str full_name
        +str username
        +str email
        +str password_hash
        +str role
        +bool is_active
        +datetime created_at
        +audit_logs
    }

    class AuditLog {
        +int id
        +int user_id
        +str ip_address
        +str endpoint
        +str method
        +int status_code
        +str details
        +datetime created_at
        +user
    }
}

namespace AIEvaluator {
    class IAIEvaluator {
        <<interface>>
        +evaluate(review) GradingSummary*
    }

    class IReviewService {
        <<interface>>
        +evaluate(review) GradingSummary*
    }

    class MockAIEvaluator {
        +evaluate(review) GradingSummary
    }

    class AIEvaluatorService {
        -IAIEvaluator evaluator
        +__init__(evaluator)
        +evaluate_review(review) GradingSummary
    }

    class PrimaryReviewService {
        -AIEvaluatorService ai_service
        +evaluate(review) GradingSummary
    }

    class FallbackReviewService {
        +evaluate(review) GradingSummary
    }

    class RetryReviewService {
        -IReviewService primary_service
        -IReviewService fallback_service
        -int max_retries
        -float base_delay
        -RetryLogger retry_logger
        +evaluate(review) GradingSummary
    }

    class RetryLogger {
        -str log_file
        +log_attempt(service_name, attempt, status, error, fallback_activated)
    }
}

namespace Payment {
    class PaymentProcessor {
        <<abstract>>
        +process_payment(amount) dict*
    }

    class CashPayment {
        +process_payment(amount) dict
    }

    class TransferPayment {
        +process_payment(amount) dict
    }

    class QRISPayment {
        +process_payment(amount) dict
    }

    class PaymentService {
        -PaymentProcessor processor
        +__init__(processor)
        +pay(amount) dict
    }
}

namespace Reporting {
    class IReportGenerator {
        <<interface>>
        +generate_report(data) str*
    }

    class IDataExporter {
        <<interface>>
        +export_data(data) str*
    }

    class TransactionReport {
        +generate_report(data) str
    }

    class TransactionExporter {
        +export_data(data) str
    }
}

namespace AuditLogging {
    class LogEntry {
        <<namedtuple>>
        +str ip_address
        +str endpoint
        +int status_code
    }

    class ILogTracker {
        <<abstract>>
        +record_log(entry)*
        +get_frequency_by_status()*
    }

    class MemoryLogTracker {
        +list history
        +Counter status_counter
        +defaultdict endpoints_by_status
        +set unique_ips
        +record_log(entry)
        +get_frequency_by_status()
        +get_summary()
    }
}

Category "1" --> "0..*" Menu : memiliki
Ingredient "1" --> "0..*" InventoryMovement : memiliki
Order "1" --> "1..*" OrderItem : terdiri dari
Menu "1" --> "0..*" OrderItem : digunakan
Order "1" --> "0..1" Transaction : memiliki
User "0..1" --> "0..*" AuditLog : menghasilkan

IAIEvaluator <|.. MockAIEvaluator : implements
AIEvaluatorService --> IAIEvaluator : dependency injection
IReviewService <|.. PrimaryReviewService : implements
IReviewService <|.. FallbackReviewService : implements
PrimaryReviewService --> AIEvaluatorService : menggunakan
RetryReviewService --> IReviewService : primary dan fallback
RetryReviewService --> RetryLogger : mencatat percobaan

PaymentProcessor <|-- CashPayment
PaymentProcessor <|-- TransferPayment
PaymentProcessor <|-- QRISPayment
PaymentService --> PaymentProcessor : dependency injection

IReportGenerator <|.. TransactionReport : implements
IDataExporter <|.. TransactionExporter : implements

ILogTracker <|.. MemoryLogTracker : implements
MemoryLogTracker --> LogEntry : menyimpan
```

## 3. Penjelasan Kelas

### A. Database Models

Bagian ini berisi sembilan kelas model yang merepresentasikan tabel pada database.

1. **Category**: Menyimpan kategori menu restoran.
2. **Menu**: Menyimpan informasi menu, harga, deskripsi, dan ketersediaan.
3. **Ingredient**: Menyimpan data bahan baku dan jumlah stok.
4. **InventoryMovement**: Mencatat pergerakan stok bahan baku.
5. **Order**: Menyimpan informasi pesanan pelanggan.
6. **OrderItem**: Menyimpan detail item pada setiap pesanan.
7. **Transaction**: Menyimpan informasi pembayaran pesanan.
8. **User**: Menyimpan informasi pengguna sistem.
9. **AuditLog**: Menyimpan riwayat aktivitas sistem.

### B. AI Evaluator dan Retry Fallback

Bagian ini mengelola evaluasi ulasan pelanggan.

- **IAIEvaluator** merupakan interface untuk evaluator.
- **IReviewService** merupakan interface layanan evaluasi ulasan.
- **MockAIEvaluator** merupakan implementasi evaluator berbasis simulasi.
- **AIEvaluatorService** menjalankan evaluasi melalui dependency injection dan memvalidasi hasil menggunakan `GradingSummary`.
- **PrimaryReviewService** menggunakan layanan evaluator utama.
- **FallbackReviewService** menyediakan evaluasi alternatif.
- **RetryReviewService** mengatur percobaan ulang dan penggunaan fallback.
- **RetryLogger** mencatat percobaan layanan dalam format JSON.

### C. Payment Strategy

Bagian pembayaran menerapkan pola Strategy.

- **PaymentProcessor** merupakan abstract class.
- **CashPayment** menangani pembayaran tunai.
- **TransferPayment** menangani pembayaran transfer.
- **QRISPayment** menangani pembayaran QRIS.
- **PaymentService** menjalankan proses pembayaran melalui objek `PaymentProcessor` yang diberikan.

### D. Reporting

Bagian ini menyediakan abstraksi untuk laporan dan ekspor transaksi.

- **IReportGenerator** merupakan interface pembuat laporan.
- **IDataExporter** merupakan interface ekspor data.
- **TransactionReport** mengimplementasikan pembuatan laporan transaksi.
- **TransactionExporter** mengimplementasikan ekspor data transaksi.

### E. Audit Logging

Bagian ini mengelola pencatatan aktivitas sistem.

- **LogEntry** merupakan struktur data immutable menggunakan `namedtuple`.
- **ILogTracker** merupakan abstract class untuk pencatatan log.
- **MemoryLogTracker** mengimplementasikan penyimpanan dan pengelompokan log di memori menggunakan `list`, `Counter`, `defaultdict`, dan `set`.

Penyimpanan riwayat audit permanen dilakukan melalui fungsi pada `audit_log_service.py` dan repository database. Fungsi tersebut tidak digambarkan sebagai kelas karena merupakan fungsi tingkat modul.

## 4. Penerapan Prinsip SOLID

1. **Single Responsibility Principle (SRP)**: Setiap kelas memiliki tanggung jawab tertentu, misalnya `PaymentService` menangani proses pembayaran, sedangkan `RetryLogger` menangani pencatatan percobaan ulang.
2. **Open/Closed Principle (OCP)**: Implementasi pembayaran dapat ditambahkan melalui turunan `PaymentProcessor` tanpa mengubah struktur utama `PaymentService`.
3. **Liskov Substitution Principle (LSP)**: Implementasi `CashPayment`, `TransferPayment`, dan `QRISPayment` dapat digunakan melalui abstraksi `PaymentProcessor`.
4. **Interface Segregation Principle (ISP)**: Interface seperti `IAIEvaluator`, `IReviewService`, `IReportGenerator`, dan `IDataExporter` memisahkan kontrak berdasarkan kebutuhan masing-masing.
5. **Dependency Inversion Principle (DIP)**: `PaymentService` bergantung pada abstraksi `PaymentProcessor`, sedangkan `AIEvaluatorService` menerima abstraksi `IAIEvaluator` melalui dependency injection.

## 5. Kesimpulan

Class Diagram AYMA RestoManage menunjukkan pemisahan tanggung jawab antara model database, layanan bisnis, evaluasi ulasan, pembayaran, pelaporan, dan audit logging. Penggunaan interface, abstract class, dependency injection, serta pola Strategy membantu membuat struktur aplikasi lebih modular dan mudah dikembangkan.
