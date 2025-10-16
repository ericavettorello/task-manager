"""
Модуль с клавиатурами для бота.
Здесь создаются кнопки для удобного взаимодействия с пользователем.
"""

from aiogram.types import ReplyKeyboardMarkup, KeyboardButton


def get_main_keyboard() -> ReplyKeyboardMarkup:
    """
    Создаёт главную клавиатуру с основными командами.
    
    Returns:
        ReplyKeyboardMarkup: клавиатура с кнопками
    """
    # Создаём клавиатуру (resize_keyboard=True делает кнопки компактными)
    keyboard = ReplyKeyboardMarkup(
        keyboard=[
            [
                KeyboardButton(text="➕ Добавить задачу"),
                KeyboardButton(text="📋 Список задач")
            ],
            [
                KeyboardButton(text="📊 Экспорт в CSV"),
                KeyboardButton(text="ℹ️ Помощь")
            ]
        ],
        resize_keyboard=True  # Делает кнопки меньше
    )
    
    return keyboard

