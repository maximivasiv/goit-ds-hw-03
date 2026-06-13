import json
from pymongo import MongoClient


def import_json_to_mongodb():

    uri = uri = "mongodb+srv://goitlearn:0311977a@cluster0.ih8hok3.mongodb.net/?retryWrites=true&w=majority"

    client = MongoClient(uri)


    db = client["quotes_database"]

    # Визначаємо колекції
    quotes_collection = db["quotes"]
    authors_collection = db["authors"]


    try:
        with open("quotes.json", "r", encoding="utf-8") as f:
            quotes_list = json.load(f)
           
            quotes_collection.delete_many({})
         
            if quotes_list:
                quotes_collection.insert_many(quotes_list)
                print(
                    f"Успішно імпортовано {len(quotes_list)} цитат до колекції 'quotes'."
                )
    except FileNotFoundError:
        print("Помилка: файл quotes.json не знайдено.")

  
    try:
        with open("authors.json", "r", encoding="utf-8") as f:
            authors_list = json.load(f)
          
            authors_collection.delete_many({})
        
            if authors_list:
                authors_collection.insert_many(authors_list)
                print(
                    f"Успішно імпортовано {len(authors_list)} авторів до колекції 'authors'."
                )
    except FileNotFoundError:
        print("Помилка: файл authors.json не знайдено.")

   
    client.close()


if __name__ == "__main__":
    import_json_to_mongodb()