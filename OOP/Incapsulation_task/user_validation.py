import re

class UserError(Exception):
    """Ошибка вводя данных"""

class InvalidEmail(UserError):
    """неверный формат заполнения почты"""

class InvalidPassword(UserError):
    """Неверный формат заполнения пароля"""

class User:
    __slots__ = ('email', 'age', 'password')
    def __init__(self, email: str, age: int, password: str) -> None:
        self.age: int = age
        self.email: str = email
        self.password: str = password

    @property
    def age(self) -> int:
        return self.age

    @age.setter
    def age(self, value) -> None:
        if self._validate_age(value):
            self.age = value

    @property
    def email(self) -> str:
        return self.email

    @email.setter
    def email(self, value: str) -> None:
        if self._validate_email(value):
            self.email = value

    @property
    def password(self) -> str:
        return self.password

    @password.setter
    def password(self, value: str) -> None:
        if self._validate_password(value):
            self.password = value

    def setter(self, value: str) -> None:
        self.check_password(value)
        self.password = self._hash_password(value)

    @staticmethod
    def _validate_age(value: int) -> bool:
        if not 0 <= value <= 150:
            raise UserError(f"Invalid age: {value!r}")
        return True

    @staticmethod
    def _validate_email(email: str) -> bool:
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9-]+(\.[a-zA-Z0-9-]+)+'
        if not re.fullmatch(pattern, email):
            raise InvalidEmail(f"Invalid email format: {email!r}")
        return True

    @staticmethod
    def _validate_password(value: str) -> None:
        if not 1 <= len(value) <= 100:
            raise InvalidPassword(f"Invalid password length: {value!r}")
        if isinstance(value, bool):
            raise InvalidPassword

    def _hash_password(self, password: str) -> str:
        self._validate_password(password)

        hash_value = 4567

        for char in password:
            hash_value = ((hash_value << 5) + hash_value) + ord(char)
            hash_value = hash_value & 0xFFFFFFFF

        return hex(hash_value)

    def check_password(self, password: str) -> bool:
        return self._hash_password(password) == self.password

user = User(
    'test@testov.com',
    22,
    'R21'
)
print(f"One way hashed password {user._hash_password(user.password)}")