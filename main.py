"""
Главный файл запуска Telegram-бота для управления задачами.

Этот бот позволяет:
- Добавлять задачи в общий список
- Просматривать все задачи
- Экспортировать задачи в CSV-файл

Автор: ZEROCODING
"""

import asyncio
import logging
from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode

from config.settings import BOT_TOKEN
from database.db_manager import init_db
from handlers import command_handlers


# Настройка логирования для отслеживания работы бота
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


async def main():
    """
    Главная функция запуска бота.
    Инициализирует базу данных, создаёт бота и запускает polling.
    """
    # Инициализируем базу данных (создаём таблицы, если их нет)
    init_db()
    logger.info("База данных инициализирована")
    
    # Создаём объект бота
    bot = Bot(
        token=BOT_TOKEN,
        default=DefaultBotProperties(parse_mode=ParseMode.HTML)
    )
    
    # Создаём диспетчер для обработки сообщений
    dp = Dispatcher()
    
    # Регистрируем роутер с обработчиками команд
    dp.include_router(command_handlers.router)
    
    logger.info("Бот запущен и готов к работе!")
    
    try:
        # Запускаем polling (бот начинает получать обновления от Telegram)
        # skip_updates=True - пропускаем все сообщения, которые были во время оффлайна
        await dp.start_polling(bot, skip_updates=True)
    finally:
        # Закрываем сессию бота при завершении работы
        await bot.session.close()


if __name__ == '__main__':
    """
    Точка входа в программу.
    Запускает асинхронную функцию main().
    """
    try:
        # Запускаем асинхронную функцию main
        asyncio.run(main())
    except KeyboardInterrupt:
        # Обрабатываем остановку бота через Ctrl+C
        logger.info("Бот остановлен пользователем")
    except Exception as e:
        # Логируем любые другие ошибки
        logger.error(f"Критическая ошибка: {e}")

