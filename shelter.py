import json
import logging
from animals import Animal, Dog, Cat, Parrot, Hamster


class Shelter:
    def __init__(self):
        self.animals = []

    def add_animal(self, animal):
        self.animals.append(animal)
        logging.info(f"Добавлен {animal.__class__.__name__.lower()} {animal.name}, возраст {animal.age}")
        print(f"✅ {animal} добавлен в приют.")

    def remove_animal(self, name):
        animal = self.find_by_name(name)
        if animal:
            self.animals.remove(animal)
            logging.info(f"Удалён питомец {name}")
            print(f"🗑️ {name} удалён из приюта.")
        else:
            logging.warning(f"Ошибка удаления: животное {name} не найдено")
            print(f"❌ Животное «{name}» не найдено.")

    def find_by_name(self, name):
        for animal in self.animals:
            if animal.name.lower() == name.lower():
                return animal
        logging.warning(f"Поиск: животное {name} не найдено")
        return None

    def show_all(self):
        if not self.animals:
            print("Приют пуст.")
            return
        print(f"\n{'='*40}")
        print(f"  Животные в приюте ({len(self.animals)} шт.)")
        print(f"{'='*40}")
        for animal in self.animals:
            print(f"  {animal.info()}")
        print(f"{'='*40}\n")

    def stats(self):
        if not self.animals:
            print("Нет данных для статистики.")
            return
        avg_age = sum(a.age for a in self.animals) / len(self.animals)
        oldest = max(self.animals, key=lambda a: a.age)
        print(f"\n📊 Статистика:")
        print(f"   Всего животных: {len(self.animals)}")
        print(f"   Средний возраст: {avg_age:.1f} лет")
        print(f"   Самый старый: {oldest.name} ({oldest.age} лет)")

    def adopt(self, name):
        """Система усыновления"""
        animal = self.find_by_name(name)
        if animal:
            self.animals.remove(animal)
            logging.info(f"Животное {name} усыновлено и покинуло приют")
            print(f"🏠 {name} нашёл новый дом! Удачи!")
        else:
            print(f"❌ Животное «{name}» не найдено.")

    def save_to_file(self, filename="shelter.json"):
        data = [a.to_dict() for a in self.animals]
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        logging.info(f"Данные сохранены в {filename}")
        print(f"💾 Сохранено {len(data)} животных в {filename}")

    def load_from_file(self, filename="shelter.json"):
        type_map = {"Dog": Dog, "Cat": Cat, "Parrot": Parrot, "Hamster": Hamster}
        try:
            with open(filename, "r", encoding="utf-8") as f:
                data = json.load(f)
            self.animals = []
            for item in data:
                cls = type_map.get(item["type"])
                if cls:
                    self.animals.append(cls(item["name"], item["age"], item["weight"]))
            logging.info(f"Загружено {len(self.animals)} животных из {filename}")
            print(f"📂 Загружено {len(self.animals)} животных из {filename}")
        except FileNotFoundError:
            logging.warning(f"Файл {filename} не найден")
            print(f"⚠️ Файл {filename} не найден.")
        except Exception as e:
            logging.error(f"Ошибка загрузки: {e}")
            print(f"❌ Ошибка загрузки: {e}")

    def __len__(self):
        return len(self.animals)

    def __repr__(self):
        return f"Shelter(animals={len(self.animals)})"
