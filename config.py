import os

ADMIN_LOGIN = "admin"
ADMIN_PASSWORD = "onlygym59"
VK_TOKEN = os.getenv("VK_TOKEN", "")
VK_DOMAIN = "onlygym59"

GYM_INFO = {
    "address": "г. Пермь, ул. Василия Каменского, 4Б",
    "phone": "+7 (950) 455-09-05",
    "vk": "https://vk.ru/onlygym59",
    "schedule": [
        "ПН–ПТ: 8:00–21:45",
        "СБ: 10:00–19:45",
        "ВС: выходной",
    ],
    "prices": [
        {"title": "Безлимитный на 3 месяца", "price": "7 700 ₽"},
        {"title": "Безлимитный на 1 месяц", "price": "3 200 ₽"},
        {"title": "Абонемент на 12 занятий", "price": "2 900 ₽"},
        {"title": "Абонемент на 8 занятий", "price": "2 600 ₽"},
        {"title": "Разовое посещение", "price": "750 ₽"},
        {"title": "Персональная тренировка", "price": "от 1 500 ₽"},
    ],
}