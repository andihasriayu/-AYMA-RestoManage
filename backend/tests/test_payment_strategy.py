
from decimal import Decimal

from app.business_logic.payment_strategy import (
    CashPayment,
    TransferPayment,
    QRISPayment
)

from app.business_logic.payment_service import PaymentService

from app.business_logic.report_interfaces import (
    IReportGenerator,
    IDataExporter,
    TransactionReport,
    TransactionExporter
)


# Pengujian OCP, LSP, dan Polymorphism
def test_all_payment_methods():
    payment_methods = [
        CashPayment(),
        TransferPayment(),
        QRISPayment()
    ]

    for method in payment_methods:
        service = PaymentService(method)
        result = service.pay(Decimal("50000"))

        assert result["payment_status"] == "PAID"
        assert result["payment_method"] in [
            "CASH",
            "TRANSFER",
            "QRIS"
        ]


# Pengujian validasi nominal pembayaran
def test_invalid_payment_amount():
    service = PaymentService(CashPayment())

    try:
        service.pay(Decimal("0"))
        assert False, "Seharusnya menghasilkan ValueError"
    except ValueError:
        assert True


# Pengujian ISP
def test_interface_segregation():
    report = TransactionReport()
    exporter = TransactionExporter()

    report_result = report.generate_report({
        "total_transactions": 5,
        "total_revenue": 250000
    })

    export_result = exporter.export_data({
        "transaction_id": 1,
        "total_revenue": 250000
    })

    assert isinstance(report, IReportGenerator)
    assert isinstance(exporter, IDataExporter)

    assert "Laporan Transaksi" in report_result
    assert "Total Transaksi: 5" in report_result
    assert "250000" in export_result
    assert "ID,Total" in export_result


# Pengujian DIP dan Polymorphism
def test_dependency_injection_and_polymorphism():
    payment_methods = [
        CashPayment(),
        TransferPayment(),
        QRISPayment()
    ]

    for payment_method in payment_methods:
        service = PaymentService(payment_method)
        result = service.pay(Decimal("100000"))

        assert result["payment_status"] == "PAID"
        assert result["paid_at"] is not None


# Pengujian pembayaran dengan nominal negatif
def test_negative_payment_amount():
    service = PaymentService(QRISPayment())

    try:
        service.pay(Decimal("-10000"))
        assert False, "Seharusnya menghasilkan ValueError"
    except ValueError:
        assert True
