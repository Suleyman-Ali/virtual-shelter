import logging


class Animal:
    def __init__(self, name, age, weight):
        self.name = name
        self.age = age
        self.weight = weight
        self.__health = 100  # приватный атрибут

    def get_health(self):
        return self.__health

    def set_health(self, value):
        if 0 <= value <= 100:
            self.__health = value

    def speak(self):
        return "..."

    def eat(self, food):
        logging.info(f"Животное {self.name} съело {food}")
        self.__health = min(100, self.__health + 5)
        return f"{self.name} ест {food}"

    def info(self):
        return f"{self.name} | возраст: {self.age} | вес: {self.weight}кг | здоровье: {self.__health}"

    def to_dict(self):
        return {
            "type": self.__class__.__name__,
            "name": self.name,
            "age": self.age,
            "weight": self.weight,
        }

    def __str__(self):
        return f"[{self.__class__.__name__}] {self.name}, {self.age} лет"

    def __repr__(self):
        return f"{self.__class__.__name__}(name={self.name!r}, age={self.age})"


class Dog(Animal):
    def speak(self):
        return "Гав!"

    def fetch(self, item="мяч"):
        return f"{self.name} принёс {item}!"


class Cat(Animal):
    def speak(self):
        return "Мяу!"

    def purr(self):
        return f"{self.name} мурлычет... ♪"


class Parrot(Animal):
    def speak(self):
        return "Привет!"

    def repeat(self, phrase):
        return f"{self.name} повторяет: «{phrase}»"


class Hamster(Animal):
    """Бонусный класс"""
    def speak(self):
        return "Пи-пи!"

    def run_wheel(self):
        return f"{self.name} бежит в колесе!"
