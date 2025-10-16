"""
Модуль настроек бота.
Здесь хранятся все конфигурационные параметры.
"""

import os
from dotenv import load_dotenv

# Загружаем переменные окружения из .env файла
load_dotenv()

# Токен бота Telegram (получить у @BotFather)
# В файле .env должна быть строка: BOT_TOKEN=ваш_токен_здесь
BOT_TOKEN = os.getenv('BOT_TOKEN')

# Путь к базе данных SQLite
DATABASE_PATH = 'tasks.db'

# Проверка наличия токена
if not BOT_TOKEN:
    raise ValueError(
        "⚠️ Токен бота не найден!\n"
        "Создайте файл .env в корне проекта и добавьте строку:\n"
        "BOT_TOKEN=ваш_токен_от_BotFather"
    )

