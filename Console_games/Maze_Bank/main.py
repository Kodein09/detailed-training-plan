from .src.auth.login import Login

class MazeBank:
    def __init__(self, phone_number: int, first_name: str, last_name: str, IIN: int):
        self._phone_number = phone_number
        self._first_name = first_name
        self._last_name = last_name
        self._IIN = IIN

    def is_logged(self):
        return Login().login(self._phone_number)

    def is_registered(self):
        pass

    def personal_account(self):
        pass