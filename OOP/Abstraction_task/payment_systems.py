#############################
#PAYMENT SYSTEMS
#############################

import re

from uuid import uuid4
from typing import Any
from decimal import Decimal
from abc import ABC, abstractmethod

class TransactionError(Exception):
    """Базовая ошибка транзакций."""

class NegativeAmountError(TransactionError):
    """Сумма не может быть меньше или равно 0."""

class TransactionIdNotFoundError(TransactionError):
    """ID Транзакций не было найдено."""

def _validate_amount(amount: float) -> None:
    if amount <= 0:
        raise NegativeAmountError(f"Amount can't be lower or equal to zero: {amount}")

class PaymentProcessor(ABC):
    @abstractmethod
    def pay(self, amount: float) -> None:
        """Процесс оплаты."""

    @abstractmethod
    def refund(self, transaction_id: str) -> None:
        """Возврат денежных средств."""

class CardProcessor(PaymentProcessor):
    def __init__(self) -> None:
        self._card: Decimal = Decimal(0)
        self._transactions: dict[str, Decimal] = {}

    def pay(self, amount: float) -> None:
        _validate_amount(amount)
        transactions_id = uuid4().hex
        print(transactions_id)
        self._card += amount
        self._transactions[transactions_id] = Decimal(amount)

    def refund(self, transaction_id: str) -> None:
        if self._card < self._transactions[transaction_id]:
            raise ValueError("Don't have money on the card to refund")
        self._card -= self._transactions[transaction_id]

class PayPalProcessor(PaymentProcessor):
    def __init__(self) -> None:
        self._paypal: Decimal = Decimal(0)
        self._transactions: dict[str, Decimal] = {}

    def pay(self, amount: float) -> None:
        _validate_amount(amount)
        transaction_id = uuid4().hex
        print(transaction_id)
        self._paypal += amount
        self._transactions[transaction_id] = Decimal(amount)

    def refund(self, transaction_id: str) -> None:
        if self._paypal < self._transactions[transaction_id]:
            raise ValueError("Don't have money on the card to refund")
        self._paypal -= self._transactions[transaction_id]

class CryptoProcessor(PaymentProcessor):
    def __init__(self) -> None:
        self._crypto: Decimal = Decimal(0)
        self._transactions: dict[str, Decimal] = {}

    def pay(self, amount: float) -> None:
        _validate_amount(amount)
        transaction_id = uuid4().hex
        print(transaction_id)
        self._transactions[transaction_id] = Decimal(amount)
        self._crypto += amount

    def refund(self, transaction_id: str) -> None:
        if self._crypto < self._transactions[transaction_id]:
            raise ValueError("Can't refund in to negative balance")
        self._crypto -= self._transactions[transaction_id]

class Checkout:
    def __init__(self, processor: PaymentProcessor) -> None:
        self._processor = processor

    def pay(self, amount: float) -> str:
        self._processor.pay(amount)
        return f"The money transfer was successfully: {amount}"

    def refund(self, transaction_id: str) -> Any:
        self._processor.refund(transaction_id)


if __name__ == '__main__':
    checkout = Checkout(CardProcessor())
    tx = checkout.pay(Decimal("100.50"))
    print(f"Paid, transaction: {tx}")
    print(f"Refund: {checkout.refund(tx)}")

import pytest

@pytest.fixture(params=['card', 'paypal', 'crypto'])
def payment(request) -> PaymentProcessor:
    result = None
    if request.param == 'card':
        result = CardProcessor()
    elif request.param == 'paypal':
        result = PayPalProcessor()
    elif request.param == 'crypto':
        result = CryptoProcessor()

    return result

def test_negative_amount(payment):
    with pytest.raises(NegativeAmountError):
        payment.pay(-5)

def test_zero_amount(payment):
    with pytest.raises(TransactionError):
        payment.pay(0)