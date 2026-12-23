
from decimal import Decimal

from app.business_logic.payment_strategy import PaymentProcessor


class PaymentService:
    def __init__(self, processor: PaymentProcessor):
        self.processor = processor

    def pay(self, amount: Decimal) -> dict:
        return self.processor.process_payment(amount)
