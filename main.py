import sys
from pymongo import MongoClient
from pymongo.errors import PyMongoError


def get_database():
    uri = "mongodb+srv://goitlearn:0311977a@cluster0.ih8hok3.mongodb.net/?retryWrites=true&w=majority"
    try:
        client = MongoClient(uri)
        return client["cats_database"]
    except PyMongoError as e:
        print(f"Помилка підключення: {e}")
        sys.exit(1)


def create_initial_data(db):
    try:
        db["cats"].delete_many({})
        sample_cats = [
            {
                "name": "barsik",
                "age": 3,
                "features": ["ходить в капці", "дає себе гладити", "рудий"],
            },
            {
                "name": "murzik",
                "age": 5,
                "features": ["спить на клавіатурі", "сірий"],
            },
        ]
        db["cats"].insert_many(sample_cats)
    except PyMongoError as e:
        print(f"Помилка ініціалізації: {e}")


def read_all_cats(db):
    try:
        cats = db["cats"].find()
        for cat in cats:
            print(cat)
    except PyMongoError as e:
        print(f"Помилка читання: {e}")


def read_cat_by_name(db, name):
    try:
        cat = db["cats"].find_one({"name": name})
        if cat:
            print(cat)
        else:
            print(f"Кота з ім'ям {name} не знайдено.")
    except PyMongoError as e:
        print(f"Помилка пошуку: {e}")


def update_cat_age(db, name, new_age):
    try:
        result = db["cats"].update_one(
            {"name": name}, {"$set": {"age": new_age}}
        )
        if result.matched_count:
            print(f"Вік кота {name} успішно оновлено.")
        else:
            print(f"Кота з ім'ям {name} не знайдено.")
    except PyMongoError as e:
        print(f"Помилка оновлення віку: {e}")


def add_cat_feature(db, name, new_feature):
    try:
        result = db["cats"].update_one(
            {"name": name}, {"$addToSet": {"features": new_feature}}
        )
        if result.matched_count:
            print(f"Характеристику додано коту {name}.")
        else:
            print(f"Кота з ім'ям {name} не знайдено.")
    except PyMongoError as e:
        print(f"Помилка додавання характеристики: {e}")


def delete_cat_by_name(db, name):
    try:
        result = db["cats"].delete_one({"name": name})
        if result.deleted_count:
            print(f"Кота {name} видалено.")
        else:
            print(f"Кота з ім'ям {name} не знайдено.")
    except PyMongoError as e:
        print(f"Помилка видалення кота: {e}")


def delete_all_cats(db):
    try:
        result = db["cats"].delete_many({})
        print(f"Видалено всі записи. Кількість: {result.deleted_count}")
    except PyMongoError as e:
        print(f"Помилка очищення колекції: {e}")


if __name__ == "__main__":
    database = get_database()

    print("--- Ініціалізація початкових даних ---")
    create_initial_data(database)

    print("\n--- Виведення всіх котів ---")
    read_all_cats(database)

    print("\n--- Пошук кота 'barsik' ---")
    read_cat_by_name(database, "barsik")

    print("\n--- Оновлення віку 'barsik' на 4 роки ---")
    update_cat_age(database, "barsik", 4)

    print("\n--- Додавання характеристики 'barsik' ---")
    add_cat_feature(database, "barsik", "любить рибу")

    print("\n--- Перевірка змін для 'barsik' ---")
    read_cat_by_name(database, "barsik")

    print("\n--- Видалення кота 'murzik' ---")
    delete_cat_by_name(database, "murzik")

    print("\n--- Повторне виведення всіх котів ---")
    read_all_cats(database)

    print("\n--- Видалення всіх котів ---")
    delete_all_cats(database)