import math


class TemperatureError(Exception):
    """Базовое исключение для ошибок температуры"""

class BelowAbsoluteZero(TemperatureError, ValueError):
    """Температура ниже абсолютного нуля"""

class Temperature:
    __slots__ = ['_kelvin']
    _ZERO_CELSIUS = -273.15

    def __init__(self, kelvin: float = 0.0) -> None:
        self._kelvin = kelvin

    @classmethod
    def from_celsius(cls, value: float = 0.0) -> "Temperature":
        obj = cls()
        obj.celsius = value
        return obj

    #KELVIN
    @property
    def kelvin(self) -> str:
        return f"temperature in kelvin: {self._kelvin}K"

    @kelvin.setter
    def kelvin(self, value: float) -> None:
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise TypeError(f"Temperature must be a number, got {type(value).__name__}")
        if not math.isfinite(value):
            raise TemperatureError(f"Temperature must be finite, got {type(value)}")
        if value < 0:
            raise BelowAbsoluteZero(f"Below absolute zero: {value:.2f} K")
        self._kelvin = float(value)

    @property
    def celsius(self) -> float:
        return self._kelvin - self._ZERO_CELSIUS

    @celsius.setter
    def celsius(self, value: float) -> None:
        pass


temp = Temperature(50)
print(temp.celsius)
print(temp.fahrenheit)
print(temp.kelvin)
