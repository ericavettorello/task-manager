@echo off
chcp 65001 >nul
echo ====================================
echo   Telegram Task Manager Bot
echo   Запуск бота...
echo ====================================
echo.

REM Проверка наличия Python
python --version >nul 2>&1
if errorlevel 1 (
    echo [ОШИБКА] Python не найден!
    echo Установите Python с https://www.python.org/downloads/
    pause
    exit /b 1
)

REM Проверка наличия .env файла
if not exist .env (
    echo [ПРЕДУПРЕЖДЕНИЕ] Файл .env не найден!
    echo.
    echo Создайте файл .env в корне проекта и добавьте:
    echo BOT_TOKEN=ваш_токен_от_BotFather
    echo.
    pause
    exit /b 1
)

REM Запуск бота
echo Запуск бота...
echo.
python main.py

REM Если бот упал с ошибкой, окно не закроется
if errorlevel 1 (
    echo.
    echo [ОШИБКА] Бот завершился с ошибкой!
    pause
)

