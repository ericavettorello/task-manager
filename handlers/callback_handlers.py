"""
Модуль для обработчиков callback-кнопок.

В данный момент не используется, но может быть полезен для расширения функционала.
Например, для добавления inline-кнопок с действиями над задачами:
- Удалить задачу
- Отметить как выполненную
- Редактировать задачу
"""

from aiogram import Router
from aiogram.types import CallbackQuery

# Создаём роутер для callback-обработчиков
router = Router()


# Пример callback-обработчика (закомментирован, так как пока не используется)
"""
@router.callback_query(F.data.startswith("task_"))
async def process_task_callback(callback: CallbackQuery):
    # Получаем ID задачи из callback_data
    task_id = callback.data.split("_")[1]
    
    # Здесь можно добавить логику обработки
    await callback.answer(f"Вы выбрали задачу #{task_id}")
"""

