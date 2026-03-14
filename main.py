import logging
from animals import Dog, Cat, Parrot, Hamster
from shelter import Shelter

# Настройка логирования
logging.basicConfig(
    filename="shelter.log",
    level=logging.INFO,
    format="%(asctime)s - %(message)s"
)


def get_animal_from_input():
    """Считывает данные нового животного с клавиатуры"""
    types = {"1": Dog, "2": Cat, "3": Parrot, "4": Hamster}
    print("\nВыберите вид животного:")
    print("  1 - Собака  2 - Кот  3 - Попугай  4 - Хомяк")
    choice = input("Вид: ").strip()
    cls = types.get(choice)
    if not cls:
        print("❌ Неверный выбор вида.")
        return None

    name = input("Имя: ").strip()
    if not name:
        print("❌ Имя не может быть пустым.")
        return None

    try:
        age = int(input("Возраст (лет): "))
        weight = float(input("Вес (кг): "))
        if age < 0 or weight <= 0:
            raise ValueError
    except ValueError:
        logging.error("Неверный возраст или вес при добавлении животного")
        print("❌ Неверный возраст или вес.")
        return None

    return cls(name, age, weight)


def menu():
    shelter = Shelter()
    shelter.load_from_file()  # загружаем сохранённых животных при старте

    print("\n🐾 Добро пожаловать в виртуальный приют!")

    while True:
        print("\n--- МЕНЮ ---")
        print("1 - Добавить животное")
        print("2 - Показать всех")
        print("3 - Найти по имени")
        print("4 - Удалить животное")
        print("5 - Покормить животное")
        print("6 - Усыновить животное")
        print("7 - Статистика")
        print("8 - Сохранить")
        print("0 - Выход")

        choice = input("\nВыберите действие: ").strip()

        if choice == "1":
            animal = get_animal_from_input()
            if animal:
                shelter.add_animal(animal)

        elif choice == "2":
            shelter.show_all()

        elif choice == "3":
            name = input("Имя животного: ").strip()
            animal = shelter.find_by_name(name)
            if animal:
                print(f"🔍 Найдено: {animal.info()}")
                print(f"   Голос: {animal.speak()}")
            else:
                print(f"❌ «{name}» не найдено.")

        elif choice == "4":
            name = input("Имя животного для удаления: ").strip()
            shelter.remove_animal(name)

        elif choice == "5":
            name = input("Имя животного: ").strip()
            animal = shelter.find_by_name(name)
            if animal:
                food = input("Чем кормить: ").strip() or "кормом"
                print(animal.eat(food))
            else:
                print(f"❌ «{name}» не найдено.")

        elif choice == "6":
            name = input("Имя животного для усыновления: ").strip()
            shelter.adopt(name)

        elif choice == "7":
            shelter.stats()

        elif choice == "8":
            shelter.save_to_file()

        elif choice == "0":
            shelter.save_to_file()
            print("👋 До свидания! Данные сохранены.")
            break

        else:
            print("❌ Неверная команда.")


if __name__ == "__main__":
    menu()
