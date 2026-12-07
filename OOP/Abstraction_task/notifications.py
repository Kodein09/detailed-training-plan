from abc import ABC, abstractmethod


class Notifier(ABC):
    @abstractmethod
    def send(self, recipient: str, message: str) -> None:
        """Send a message to another user"""


class MessageError(Exception):
    """Base message error"""


class EmailMessageError(MessageError):
    """Invalid email message error"""


class SMSMessageError(MessageError):
    """Invalid sms message error"""


class TelegramMessageError(MessageError):
    """Invalid telegram message error"""


def _valid_message(message: str):
    if not message:
        raise ValueError


class EmailNotifier(Notifier):
    def send(self, recipient: str, message: str) -> None:
        pass


class SMSNotifier(Notifier):
    def send(self, recipient: str, message: str) -> None:
        pass


class TelegramNotifier(Notifier):
    def send(self, recipient: str, message: str) -> None:
        pass


class Chat:
    def __init__(self):
        self._chat: str
