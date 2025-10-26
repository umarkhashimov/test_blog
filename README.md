# ⚙️ Django Blog — Установка и запуск проекта

## 1️⃣ Клонировать репозиторий
```bash
git clone <URL_ВАШЕГО_РЕПОЗИТОРИЯ>
cd <ИМЯ_ПАПКИ_ПРОЕКТА>
```

## 2️⃣ Создать и активировать виртуальное окружение
**Windows**
```bash
python -m venv .env
.env\Scripts\activate
```
**Linux / macOS**
```bash
python3 -m venv .env
source .env/bin/activate
```

## 3️⃣ Установить зависимости
```bash
pip install -r requirements.txt
```

## 4️⃣ Настроить файл окружения
В проекте есть шаблон `.env.example`.  
Скопируйте его и переименуйте в `.env`:

```bash
cp .env.example .env
```
Отредактируйте значения в `.env`, если требуется (например, настройки базы данных, секретный ключ и др.).

## 5️⃣ Применить миграции
```bash
python manage.py makemigrations
python manage.py migrate
```

## 6️⃣ Создать суперпользователя
```bash
python manage.py createsuperuser
```

## 7️⃣ Запустить сервер разработки
```bash
python manage.py runserver
```
Откройте в браузере:  
👉 http://127.0.0.1:8000/

## 8️⃣ Готово!
Проект запущен локально.  
Теперь можно войти в админку по адресу http://127.0.0.1:8000/admin/ и начать работу.
