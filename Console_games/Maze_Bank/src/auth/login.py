from ...main import MazeBank

class Login:
    def login(self, phone_number: int, users: dict[int, dict]):
        try:
            return phone_number in users
        except Exception:
            f"The phone number {phone_number} is not registered. Please register"