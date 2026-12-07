# class BankAccountError(Exception):
#     """Базовое исключение для ошибок банковского счёта"""
#
# class InvalidAmountError(BankAccountError, ValueError):
#     """Сумма операции некорректна"""
#
# class InsufficientFundsError(BankAccountError):
#     """На счёте недостаточно средств для снятия"""
#
# class BankAccount:
#     """Банковский счёт. Все суммы - целые числа"""
#
#     __slots__ = '_balance'
#
#     def __init__(self, initial_balance: int = 0) -> None:
#         self._balance = initial_balance
#
#     @property
#     def balance(self) -> int:
#         """
#         Текущий баланс на счёте
#         :return: int
#         """
#         return self._balance
#
#     def deposit(self, amount: int) -> None:
#         """
#         Пополнение баланса на счёте
#         :param amount: int
#         :return: None
#         """
#         self._validate_amount(amount)
#         self._balance = self.balance + amount
#
#     def withdraw(self, amount: int) -> None:
#         """
#         Списывание суммы с баланса на счёте
#         :param amount: int
#         :return: None
#         """
#         self._validate_amount(amount)
#         self._balance = self.balance - amount
#
#     @staticmethod
#     def _validate_amount(amount: int) -> None:
#         """
#         Валидация суммы на отрицательное значение и на правильность типа данных
#         :param amount: int
#         :return: None
#         """
#         if not isinstance(amount, int):
#             raise TypeError(f"Amount must be int, got {type(amount).__name__}")
#         if amount <= 0:
#             raise InvalidAmountError(f"Amount must be positive, got {amount}")
#
#     def __repr__(self):
#         return f"{type(self).__name__}(balance={self.balance})"
#
# if __name__ == '__main__':
#     acc = BankAccount(100)
#     print(acc.balance)
#     acc.deposit(20)
#     print(acc.balance)
#     acc.withdraw(50)
#     print(acc.balance)



class BankAccountError(Exception):
    """Basic bank account error"""

class AccountError(BankAccountError):
    """Invalid account"""

class NegativeBalanceError(BankAccountError):
    """Negative balance error"""

class RaceConditionError(BankAccountError):
    """Race condition error"""


from decimal import Decimal

class BankAccount:
    __slots__ = "__balance"

    def _validate_negative_amount(self, amount: Decimal) -> bool:
        if amount <= 0:
            raise NegativeBalanceError()
        return True

    def balance(self) -> Decimal:
        """Current balance on the bank account"""
        return Decimal(self.__balance)

    def deposit(self, amount: Decimal) -> Decimal | str:
        """Deposit account"""
        if self._validate_negative_amount(amount):
            self.__balance += amount
            return f"Deposit operation was complete.\nNew current balance: {self.__balance}"
        return BankAccountError()

    def withdraw(self, amount: Decimal) -> Decimal | str:
        if