
from abc import ABC, abstractmethod
from decimal import Decimal
from datetime import datetime


# Abstraksi metode pembayaran
class PaymentProcessor(ABC):

    @abstractmethod
    def process_payment(self, amount: Decimal) -> dict:
        pass


# Implementasi pembayaran tunai
class CashPayment(PaymentProcessor):

    def process_payment(self, amount: Decimal) -> dict:
        if amount <= 0:
            raise ValueError("Jumlah pembayaran harus lebih dari nol.")

        return {
            "payment_method": "CASH",
            "payment_status": "PAID",
            "paid_at": datetime.now()
        }


# Implementasi pembayaran transfer
class TransferPayment(PaymentProcessor):

    def process_payment(self, amount: Decimal) -> dict:
        if amount <= 0:
            raise ValueError("Jumlah pembayaran harus lebih dari nol.")

        return {
            "payment_method": "TRANSFER",
            "payment_status": "PAID",
            "paid_at": datetime.now()
        }


# Implementasi pembayaran QRIS
class QRISPayment(PaymentProcessor):

    def process_payment(self, amount: Decimal) -> dict:
        if amount <= 0:
            raise ValueError("Jumlah pembayaran harus lebih dari nol.")

        return {
            "payment_method": "QRIS",
            "payment_status": "PAID",
            "paid_at": datetime.now()
        }
