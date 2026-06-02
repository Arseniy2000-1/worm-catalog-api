# Worm Catalog API

REST API для каталога червей - управления видами, экземплярами и записями о кормлении.

## 📋 Описание

API предоставляет возможности для ведения каталога червей, включая:
- Управление средами обитания
- Каталогизация видов червей
- Учет конкретных экземпляров
- Ведение записей о кормлении

## 🛠 Стек технологий

- **Backend:** Python, Django, Django REST Framework
- **Фильтрация:** django-filter
- **Документация:** drf-spectacular (Swagger/OpenAPI)
- **БД:** SQLite (по умолчанию)

## 📦 Установка и запуск

```bash
# Клонируйте репозиторий
git clone <ссылка_на_репозиторий>
cd worm_catalog_api

# Создайте виртуальное окружение
python -m venv venv

# Активируйте виртуальное окружение
# Для Windows:
venv\Scripts\activate
# Для Linux/Mac:
source venv/bin/activate

# Установите зависимости
pip install -r requirements.txt

# Примените миграции
python manage.py migrate

# Запустите сервер разработки
python manage.py runserver