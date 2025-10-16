"""
Модуль для работы с базой данных SQLite.
Содержит функции для создания таблиц, добавления и получения задач.
"""

import sqlite3
from datetime import datetime
from config.settings import DATABASE_PATH


def init_db():
    """
    Инициализация базы данных.
    Создает таблицу tasks, если её ещё нет.
    
    Структура таблицы:
    - id: уникальный идентификатор задачи (автоинкремент)
    - text: текст задачи
    - user: имя пользователя, который создал задачу
    - created_at: дата и время создания задачи
    """
    # Подключаемся к базе данных (файл создастся автоматически, если его нет)
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()
    
    # Создаём таблицу tasks, если её нет
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            text TEXT NOT NULL,
            user TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Сохраняем изменения и закрываем соединение
    conn.commit()
    conn.close()
    
    print("✅ База данных инициализирована")


def add_task(text: str, user: str) -> int:
    """
    Добавляет новую задачу в базу данных.
    
    Args:
        text: текст задачи
        user: имя пользователя
        
    Returns:
        id добавленной задачи
    """
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()
    
    # Вставляем новую задачу
    cursor.execute(
        'INSERT INTO tasks (text, user, created_at) VALUES (?, ?, ?)',
        (text, user, datetime.now())
    )
    
    # Получаем id последней добавленной записи
    task_id = cursor.lastrowid
    
    conn.commit()
    conn.close()
    
    return task_id


def get_all_tasks() -> list:
    """
    Получает все задачи из базы данных.
    
    Returns:
        список кортежей (id, text, user, created_at)
    """
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()
    
    # Получаем все задачи, сортируем по дате создания (новые сверху)
    cursor.execute('SELECT id, text, user, created_at FROM tasks ORDER BY created_at DESC')
    tasks = cursor.fetchall()
    
    conn.close()
    
    return tasks


def get_tasks_count() -> int:
    """
    Получает количество задач в базе данных.
    
    Returns:
        количество задач
    """
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()
    
    cursor.execute('SELECT COUNT(*) FROM tasks')
    count = cursor.fetchone()[0]
    
    conn.close()
    
    return count

