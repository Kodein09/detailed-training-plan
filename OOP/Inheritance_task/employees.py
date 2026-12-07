import random

from enum import Enum
from dataclasses import dataclass
from abc import ABC, abstractmethod
from decimal import Decimal, ROUND_HALF_UP

CENT = Decimal("0.01")

class EmployeeError(Exception):
    """Общая ошибка сотрудника"""

class EmployeeNameError(EmployeeError):
    """Ошибка в имени сотрудника"""

class EmployeeSalaryError(EmployeeError):
    """Ошибка в заработной плате сотрудника"""

class EmployeeHourError(EmployeeError):
    """Ошибка в расчётах часов у сотрудника за месяц"""

class EmployeeBonusError(EmployeeError):
    """Ошибка в расчёте бонусов у сотрудника"""

class ManagerError(EmployeeError):
    """Ошибка со стороны менеджера"""

class DeveloperError(EmployeeError):
    """Ошибка со стороны разработчика"""

class InternError(EmployeeError):
    """Ошибка со стороны интерна"""

class Employee(ABC):
    MAX_HOURS = Decimal(200)
    EXCHANGE_RATE = Decimal(500)

    def __init__(self, name: str, salary: Decimal, hours_per_month: Decimal = Decimal(160)) -> None:
        """
        Инициализация сотрудника
        :param name: Имя сотрудника
        :param salary: Фиксированная заработная плата сотрудника
        :param hours_per_month: Количество рабочих часов за месяц (не может превышать 200)
        """
        if not name.strip():
            raise EmployeeNameError("Имя не может быть пустым")
        if salary <= 0:
            raise EmployeeSalaryError(f"Зарплата должна быть больше 0: {salary}")
        if hours_per_month > self.MAX_HOURS:
            raise EmployeeHourError(f"Часы должны быть в диапазоне (0, {self.MAX_HOURS}]: {hours_per_month}")

        self.name = name
        self._salary = salary
        self._hours = hours_per_month
        self._hourly_pay = 3

    def calculate_pay(self) -> Decimal:
        """
        Расчёт почасовой заработной платы сотрудника за месяц
        :return: Зарплата сотрудника за месяц
        """
        base = self._salary / self.EXCHANGE_RATE + self._hours * self._hourly_rate()
        total = base * (1 + self._bonus_percent() / 100)
        return total.quantize(CENT, rounding=ROUND_HALF_UP)

    @abstractmethod
    def _hourly_rate(self) -> Decimal:
        """Почасовая ставка в долларах"""

    @abstractmethod
    def _bonus_percent(self) -> Decimal:
        """Бонус в процентах от фиксированной оплаты"""

    # def _currency_converter(self) -> Decimal | int | float:
    #     """
    #     Спот сделка (обмен валюты по текущему рыночному курсу)
    #     :return: Возвращает конверсированную операцию
    #     """
    #     random.seed(2)
    #     return self._salary / random.randint(450, 550)
    #
    # def _validate_hours(self) -> None:
    #     """
    #     Проверка на количество рабочих часов за месяц
    #     :return:
    #     """
    #     if self._hours >= 201:
    #         raise EmployeeHourError("Оплата происходит только до 200 часов включительно")

class Manager(Employee):
    MAX_TEAM_SIZE = 5
    BONUS_PER_MEMBER = Decimal("2.5")

    def __init__(
            self,
            name: str,
            salary: Decimal = Decimal(150_000),
            hours_per_month: Decimal = Decimal(160),
            team_size: int = 3
    )-> None:
        """
        Инициализация менеджера
        :param name: Имя сотрудника
        :param salary: Фиксированная заработная плата
        :param hours_per_month: Количество рабочих часов за месяц (не может превышать 200)
        :param team_size: Бонус команды (множитель), который зависит от численности команды (не может превышать 5)
        """
        super().__init__(name, salary, hours_per_month)
        if not 0 <= team_size <= self.MAX_TEAM_SIZE:
            raise ManagerError(f"Размер команды должен быть в диапазоне (0, {self.MAX_TEAM_SIZE})")
        self.team_size = team_size

    def _hourly_rate(self) -> Decimal:
        return Decimal(3)

    def _bonus_percent(self) -> Decimal:
        return self.BONUS_PER_MEMBER * self.team_size

    # def _validate_team(self) -> None:
    #     """
    #     Проверка на количество людей в одной команде
    #     :return: None
    #     """
    #     if self.team_size > 5:
    #         raise ManagerError("Количество людей в одной команде не может превышать 5 человек")
    #
    # def _calculate_team_bonus(self) -> Decimal | int | float:
    #     """
    #     Расчёт множителя бонуса за численность команды
    #     :return: Возврат итогового бонуса за каждого члена команды
    #     """
    #     bonus = 0
    #     for team_member in range(self.team_size):
    #         bonus += 2.5
    #     return bonus
    #
    # def calculate_pay(self) -> str:
    #     """
    #     Наследованная функция, расчёт заработной платы для менеджера с учётом бонусов за команду
    #     :return: Вычисленная заработная плата с учётом бонусов команды
    #     """
    #     self._validate_hours()
    #     self._validate_team()
    #     converted_salary = self._currency_converter()
    #     monthly_salary = (self._hours * self._hourly_pay) + converted_salary
    #     total_salary = (monthly_salary * self._calculate_team_bonus() / 100) + monthly_salary
    #     return (f"Заработная плата с учётом бонусов за команду: {total_salary:.2f} $\n"
    #             f"Заработная плата без учётов бонусов за команду: {monthly_salary:.2f} $")


@dataclass(frozen=True)
class GradeTerms:
    salary: Decimal
    hourly_rate: Decimal
    bonus_percent: Decimal

class Grade(Enum):
    JUNIOR = GradeTerms(Decimal(100_000), Decimal(3), Decimal(5))
    MIDDLE = GradeTerms(Decimal(200_000), Decimal(6), Decimal(10))
    SENIOR = GradeTerms(Decimal(300_000), Decimal(9), Decimal(15))

class Developer(Employee):
    """
    Инициализация разработчика
    """
    def __init__(self, name: str, grade: Grade, hours_per_month: Decimal = Decimal(160)):
        super().__init__(name, grade.value.salary, hours_per_month)
        self.grade = grade

    def _hourly_rate(self) -> Decimal:
        return self.grade.value.hourly_rate

    def _bonus_percent(self) -> Decimal:
        return self.grade.value.bonus_percent

    # def _calculate_grades(self):
    #     """
    #     Расчёт фиксированной заработной платы и бонусов при учёте грейда сотрудника
    #     :return: None
    #     """
    #     if self.developer_grade not in self.grades:
    #         raise DeveloperError("Grade must be Senior, Middle or Junior")
    #
    #     if self.developer_grade.lower() == 'senior':
    #         self._bonus_for_grade = 15
    #         self._salary = 300_000
    #         self._hourly_pay = 9
    #     if self.developer_grade.lower() == 'middle':
    #         self._bonus_for_grade = 10
    #         self._salary = 200_000
    #         self._hourly_pay = 6
    #     if self.developer_grade.lower() == 'junior':
    #         self._bonus_for_grade = 5
    #         self._salary = 100_000
    #         self._hourly_pay = 3

    # def calculate_pay(self) -> str:
    #     """
    #     Наследованная функция, расчёт заработной платы для разработчика с учётом бонусов по грейду.
    #     :return: Вычисленная заработная плата с учётом бонусов грейда
    #     """
        # self._validate_hours()
        # self._calculate_grades()
        # converted_salary = self._currency_converter()
        # total_salary = (self._hours * self._hourly_pay) + converted_salary
        # return f"Заработная плата {self.developer_grade} разработчика: {total_salary + ((self._bonus_for_grade/100) * total_salary):.2f} $"

class Intern(Employee):
    """
    Инициализация интерна
    """
    def __init__(self, name: str, salary: Decimal = Decimal(100_000)):
        super().__init__(name, salary)

    def _hourly_rate(self) -> Decimal:
        return Decimal(0)

    def _bonus_percent(self) -> Decimal:
        return Decimal(0)

    # def calculate_pay(self) -> str:
    #     """
    #     Функция для расчёта заработной платы интерна
    #     :return: Фиксированная конвертированная заработная плата интерна по текущему курсу
    #     """
    #     converted_salary = self._currency_converter()
    #     return f"Заработная плата интерна за месяц: {converted_salary:.2f} $"


if __name__ == '__main__':
    staff: list[Employee] = [
        Manager("A", team_size=3),
        Developer("B", Grade.SENIOR),
        Developer("C", Grade.JUNIOR),
        Intern("D")
    ]

    for employee in staff:
        print(f"{employee.name}: {employee.calculate_pay()} $")


# m = Manager('A', 100_000, 160, 3)
# print(m.calculate_pay())
#
# sd = Developer('A', 'Senior')
# md = Developer('B', 'Middle')
# jd = Developer('C', 'Junior')
# print(sd.calculate_pay())
# print(md.calculate_pay())
# print(jd.calculate_pay())
#
# i = Intern('Intern')
# print(i.calculate_pay())