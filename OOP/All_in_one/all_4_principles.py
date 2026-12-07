# Абстракция - задаёт интерфейс, то есть что умеет данный объект, но не как этот объект умеет.
# Инкапсуляция - защита внутреннего состояния от перезаписи методом скрытия от случайного или намеренного вызова.
# Наследование - возможность переиспользовать или же дополнить существующее.
# Полиморфизм - один и тот же вызов сработает по-разному для разных классов.

from abc import ABC, abstractmethod


class PaymentError(Exception):
    """Payment method error"""

class WithdrawError(PaymentError):
    """Error while trying to withdraw from account"""

class DepositError(PaymentError):
    """Error while trying to deposit to account"""


class PaymentMethod(ABC):
    """
    Abstract base class for any kind of payment.

    Abstract demonstration.
    """

    def __init__(self, owner: str) -> None:
        """Initialize owner and starting balance"""
        self._owner: str = owner

    @property
    def owner(self) -> str:
        """Get current owner"""
        return self._owner

    @abstractmethod
    def pay(self, amount: float) -> str:
        """Payment method which"""
        return "The operation was successfully completed"

class CreditCard(PaymentMethod):
    """
    Pay via bank credit card.

    Inheritance demonstration.
    """

    def __init__(self, owner: str, card_number: str, cvv: int, balance: float) -> None:
        super().__init__(owner)
        self._card_number: str = card_number
        self._cvv: int = cvv
        self._balance: float = balance

    @property
    def balance(self) -> float:
        """Getter for safe reading"""
        return self._balance

    def pay(self, amount: float) -> str:
        if self.balance < amount or amount <= 0:
            raise PaymentError(f"[Card] Deny: Insufficient funds on {self.owner} account ")

        old_balance = self.balance
        self._balance -= amount
        masked_card: str = f"**** {self._card_number[-4:]}"
        print(f"[Card {masked_card}] Withdraw {amount:.2f} from {old_balance}.\nCurrent balance: {self.balance}")

class CryptoWallet(PaymentMethod):
    """
    Crypto pay.

    Inheritance demonstration.
    """

    def __init__(self, owner: str, wallet_address: str) -> None:
        super().__init__(owner)
        self._wallet: str = wallet_address


    def pay(self, amount: float) -> str:
        """Blockchain imitation"""
        if amount <= 0:
            raise PaymentError(f"[Crypto] Transaction {amount:.2f} USDT with {self._wallet[:8]}...")

        return f"[Crypto] Transaction {amount:.2f} uSDT with {self._wallet[:8]}..."

def checkout(payment_methods: list[PaymentMethod], amount: float) -> None:
    """
    Processes payment via any provided method.

    Polymorphism demonstration.
    """
    for method in payment_methods:
        print(method.pay(amount))


if __name__ == '__main__':
    card = CreditCard(owner="Roy", card_number="4444_4443_4234_0404", cvv=111, balance=90_000.0)
    crypto = CryptoWallet(owner="Roy", wallet_address="0x71C7656EC7ab88b098defB751B7401B5f6d8976F")

    checkout(payment_methods=[card, crypto], amount=10_000)