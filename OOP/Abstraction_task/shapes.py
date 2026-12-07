# from math import pi, sqrt
# from dataclasses import dataclass
# from abc import ABC, abstractmethod
#
#
# @dataclass(slots=True, frozen=True)
# class ErrorNegative(Exception):
#     value: float
#     def _require_positive(self):
#         if self.value <= 0:
#             raise ValueError("Value must be positive")
#
# @dataclass(slots=True, frozen=True)
# class Shape(ABC):
#     __slots__ = ()
#
#     @property
#     def name(self):
#         return type(self).__name__
#
#     @abstractmethod
#     def area(self) -> float:
#         """Площадь фигуры."""
#
#     @abstractmethod
#     def perimeter(self) -> float:
#         """Периметр фигуры."""
#
#     def describe(self):
#         return f"{self.name}: area={self.area():.2f}, perimeter: {self.perimeter():.2f}"
#
# @dataclass(frozen=True, slots=True)
# class Circle(Shape):
#     radius: float
#
#     # def __post_init__(self):
#     #     if self.radius <= 0:
#     #         raise ValueError("Radius must be positive")
#     ErrorNegative(radius)
#
#     def area(self) -> float:
#         return pi * self.radius**2
#
#     def perimeter(self) -> float:
#         return 2 * pi * self.radius
#
# @dataclass(frozen=True, slots=True)
# class Triangle(Shape):
#     a: float
#     b: float
#     c: float
#
#     def __post_init__(self) -> None:
#         if min(self.a, self.b, self.c) <= 0:
#             raise ValueError("sides must be positive")
#         if self.a + self.b <= self.c or self.a + self.c <= self.b or self.b + self.c <= self.a:
#             raise ValueError("triangle inequality violated")
#
#     def area(self) -> float:
#         p = self.perimeter() / 2
#         return sqrt(p * (p - self.a)*(p - self.b) * (p - self.c))
#
#     def perimeter(self) -> float:
#         return self.a + self.b + self.c
#
# @dataclass(frozen=True, slots=True)
# class Square(Shape):
#     a: float
#
#     def __post_init__(self):
#         if self.a <= 0:
#             raise ValueError("Sides must be positive")
#
#     def area(self) -> float:
#         return self.a**2
#
#     def perimeter(self) -> float:
#         return 4 * self.a
#
# @dataclass(frozen=True, slots=True)
# class Rectangle(Shape):
#     height: float
#     width: float
#
#     def __post_init__(self):
#         if self.height <= 0 or self.width <= 0:
#             raise ValueError("Sides must be positive")
#
#     def area(self) -> float:
#         return self.height * self.width
#
#     def perimeter(self) -> float:
#         return 2 * (self.height + self.width)
#
# def total_area(shapes: list[Shape]) -> float:
#     return sum(shape.area() for shape in shapes)
#
# # shapes = Shape()
# # print(shapes)   Error raised
#
# c = Circle(20)
# t = Triangle(3, 3, 3)
# s = Square(2)
# r = Rectangle(4, 2)
#
# if __name__ == '__main__':
#     for shape in [Circle(20), Triangle(3, 3, 3), Square(4), Rectangle(3, 5)]:
#         print(shape.describe())
#     print(f"Total area: {}")

# class PaymentSystem(ABC):
#     @abstractmethod
#     def pay(self, amount: float) -> str:
#         return "All payment systems must contain this method!"
#
# class KaspiPay(PaymentSystem):
#     def pay(self, amount: float) -> str:
#         print(f"Payment {amount} dollars via Kaspi bank")
#
# class CryptoPay(PaymentSystem):
#     def pay(self, amount: float) -> str:
#         print(f"Payment {amount} dollas via crypto")
#
# kaspi = KaspiPay()
# kaspi.pay(20)
#
# crypto = CryptoPay()
# crypto.pay(100)