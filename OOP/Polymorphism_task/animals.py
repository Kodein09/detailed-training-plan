from abc import ABC, abstractmethod


class Animals(ABC):
    @abstractmethod
    def speak(self) -> str:
        """Speak function, which return the sound of the animal."""

class Dog(Animals):
    def speak(self) -> str:
        return "Woof"

class Cat(Animals):
    def speak(self) -> str:
        return "Meow"

class Cow(Animals):
    def speak(self) -> str:
        return "Moo"

class Duck(Animals):
    def speak(self) -> str:
        return "Quack"

def make_all_animal_speak(animals: list[Animals]) -> list[str]:
    return [animal.speak() for animal in animals]


if __name__ == '__main__':
    print(make_all_animal_speak([Cat(), Dog(), Cow(), Duck()]))

import pytest

@pytest.mark.parametrize(
    ("animal", "sound"),
    [(Dog(), "Woof"), (Cat(), "Meow"), (Cow(), "Moo"), (Duck(), "Quack")],
)
def test_each_animal_speak(animal, sound):
    assert animal.speak() == sound

def test_make_all_speak():
    assert make_all_animal_speak([Cat(), Dog()]) == ["Meow", "Woof"]

def test_new_animal():
    class Fish(Animals):
        def speak(self) -> str:
            return "..."

    assert make_all_animal_speak([Fish(), Cat()]) == ["...", "Meow"]