from decimal import Decimal
from typing import Generator
from abc import ABC, abstractmethod

class Vector2D(ABC):
    @abstractmethod
    def add(self) -> Decimal:
        """Add values"""

    @abstractmethod
    def sub(self) -> Decimal:
        """Sub values"""

    @abstractmethod
    def mul(self) -> Decimal:
        """Multiplication values"""

    @abstractmethod
    def eq(self) -> Decimal:
        """Equivalent values"""

    @abstractmethod
    def abs(self) -> Decimal:
        """Absolute values"""

    @abstractmethod
    def repr(self) -> Decimal:
        """Values representations"""

    @abstractmethod
    def bool(self) -> bool:
        """Boolean"""

    @abstractmethod
    def iter(self) -> Generator[Decimal, None, None]:
        """Iteration through values"""

    @abstractmethod
    def rmul(self) -> Decimal:
        """Support r multiplication (scalar * vector)"""

