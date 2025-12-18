from requests_toolbelt.multipart.encoder import MultipartEncoder
from faker import Faker
import random

fake = Faker()

category_list = ["Авто", "Книги", "Садоводство", "Хобби", "Технологии"]
city_list = ['Москва','Санкт-Петербруг', "Новосибирск", "Екатеринбург", "Нижний Новгород", "Казань"]
condition_list = ["Новый", "Б/У"]

def make_ad_data():
    return {
        "name": "Название объявления",
        "category": random.choice(category_list),
        "condition": random.choice(condition_list),
        "city": random.choice(city_list),
        "description": "Описание объявления",
        "price": str(random.randint(1, 100001)),
    }

def make_ad_encoder(ad_data):
    f = open("data/i.jfif", "rb")

    fields = ad_data.copy()
    fields["images"] = ("image.jpg", f, "image/jpeg")

    return MultipartEncoder(fields=fields), f

def update_ad_data():
    return {
        "name": "Название объявления Новое",
        "category": random.choice(category_list),
        "condition": random.choice(condition_list),
        "city": random.choice(city_list),
        "description": "Описание объявления Новое",
        "price": str(random.randint(1, 100001)),
    }

def update_ad_encoder(ad_data):
    fields = ad_data.copy()
    return MultipartEncoder(fields=fields)