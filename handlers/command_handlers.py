"""
Модуль с обработчиками команд бота.
Здесь описана логика реакции на команды пользователей.
"""

import csv
import os
from aiogram import Router, F
from aiogram.types import Message, FSInputFile
from aiogram.filters import Command, CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup

from database.db_manager import add_task, get_all_tasks, get_tasks_count
from keyboards.main_keyboard import get_main_keyboard


# Создаём роутер для регистрации обработчиков
router = Router()


# Класс состояний для добавления задачи
class AddTaskStates(StatesGroup):
    waiting_for_task = State()  # Состояние ожидания текста задачи


# ============= ОБРАБОТЧИКИ КОМАНД =============

@router.message(CommandStart())
async def cmd_start(message: Message):
    """
    Обработчик команды /start.
    Приветствует пользователя и показывает главную клавиатуру.
    """
    user_name = message.from_user.first_name
    
    welcome_text = (
        f"👋 Привет, {user_name}!\n\n"
        f"Я бот для управления задачами в команде.\n"
        f"Используй меню ниже или команды:\n\n"
        f"➕ /add — добавить задачу\n"
        f"📋 /list — показать все задачи\n"
        f"📊 /list_csv — скачать задачи в CSV\n"
        f"ℹ️ /help — показать справку"
    )
    
    await message.answer(
        welcome_text,
        reply_markup=get_main_keyboard()
    )


@router.message(Command("help"))
@router.message(F.text == "ℹ️ Помощь")
async def cmd_help(message: Message):
    """
    Обработчик команды /help и кнопки "Помощь".
    Показывает справку по использованию бота.
    """
    help_text = (
        "📚 <b>Справка по боту</b>\n\n"
        "<b>Доступные команды:</b>\n\n"
        "➕ /add — добавить новую задачу\n"
        "Бот попросит вас ввести текст задачи.\n\n"
        "📋 /list — показать все задачи\n"
        "Выводит список всех задач с информацией о создателе.\n\n"
        "📊 /list_csv — экспорт в CSV\n"
        "Создаёт и отправляет файл со всеми задачами.\n\n"
        "ℹ️ /help — показать эту справку\n\n"
        "<i>Вы также можете использовать кнопки меню!</i>"
    )
    
    await message.answer(help_text, parse_mode="HTML")


@router.message(Command("add"))
@router.message(F.text == "➕ Добавить задачу")
async def cmd_add(message: Message, state: FSMContext):
    """
    Обработчик команды /add и кнопки "Добавить задачу".
    Переводит бота в режим ожидания текста задачи.
    """
    await message.answer(
        "✍️ Введите текст задачи:\n\n"
        "<i>(Для отмены отправьте /cancel)</i>",
        parse_mode="HTML"
    )
    
    # Переводим пользователя в состояние ожидания задачи
    await state.set_state(AddTaskStates.waiting_for_task)


@router.message(AddTaskStates.waiting_for_task, Command("cancel"))
async def cancel_add_task(message: Message, state: FSMContext):
    """
    Обработчик отмены добавления задачи.
    """
    await state.clear()
    await message.answer(
        "❌ Добавление задачи отменено.",
        reply_markup=get_main_keyboard()
    )


@router.message(AddTaskStates.waiting_for_task)
async def process_add_task(message: Message, state: FSMContext):
    """
    Обработчик получения текста задачи.
    Сохраняет задачу в базу данных.
    """
    # Получаем текст задачи
    task_text = message.text
    
    # Получаем имя пользователя (или username, если нет имени)
    user_name = message.from_user.first_name or message.from_user.username or "Аноним"
    
    # Добавляем задачу в базу данных
    task_id = add_task(task_text, user_name)
    
    # Очищаем состояние
    await state.clear()
    
    # Отправляем подтверждение
    await message.answer(
        f"✅ Задача #{task_id} успешно добавлена!\n\n"
        f"📝 <b>Текст:</b> {task_text}\n"
        f"👤 <b>Автор:</b> {user_name}",
        parse_mode="HTML",
        reply_markup=get_main_keyboard()
    )


@router.message(Command("list"))
@router.message(F.text == "📋 Список задач")
async def cmd_list(message: Message):
    """
    Обработчик команды /list и кнопки "Список задач".
    Выводит все задачи из базы данных.
    """
    # Получаем все задачи
    tasks = get_all_tasks()
    
    # Если задач нет
    if not tasks:
        await message.answer(
            "📭 Список задач пуст.\n\n"
            "Добавьте первую задачу командой /add или кнопкой ниже!",
            reply_markup=get_main_keyboard()
        )
        return
    
    # Формируем текст со списком задач
    tasks_text = f"📋 <b>Список задач ({len(tasks)}):</b>\n\n"
    
    for task in tasks:
        task_id, text, user, created_at = task
        # Форматируем дату (берём только дату и время без миллисекунд)
        date_str = created_at[:16] if len(created_at) > 16 else created_at
        
        tasks_text += (
            f"<b>#{task_id}</b> | {text}\n"
            f"👤 {user} | 📅 {date_str}\n\n"
        )
    
    await message.answer(tasks_text, parse_mode="HTML")


@router.message(Command("list_csv"))
@router.message(F.text == "📊 Экспорт в CSV")
async def cmd_list_csv(message: Message):
    """
    Обработчик команды /list_csv и кнопки "Экспорт в CSV".
    Создаёт CSV-файл со всеми задачами и отправляет его пользователю.
    """
    # Получаем все задачи
    tasks = get_all_tasks()
    
    # Если задач нет
    if not tasks:
        await message.answer(
            "📭 Список задач пуст.\n\n"
            "Нечего экспортировать!",
            reply_markup=get_main_keyboard()
        )
        return
    
    # Имя файла
    csv_filename = "tasks_export.csv"
    
    # Создаём CSV-файл
    with open(csv_filename, 'w', newline='', encoding='utf-8-sig') as csvfile:
        # Создаём writer для записи в CSV
        writer = csv.writer(csvfile)
        
        # Записываем заголовки
        writer.writerow(['ID', 'Задача', 'Автор', 'Дата создания'])
        
        # Записываем задачи
        for task in tasks:
            writer.writerow(task)
    
    # Отправляем файл пользователю
    file = FSInputFile(csv_filename)
    await message.answer_document(
        file,
        caption=f"📊 Экспорт задач\n\nВсего задач: {len(tasks)}"
    )
    
    # Удаляем временный файл
    os.remove(csv_filename)

