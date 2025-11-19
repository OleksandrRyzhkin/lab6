# FastAPI Project


## Структура проєкту

```
app/
├── main.py                 # Точка входу FastAPI додатку
├── core/                   # Основні налаштування
│   ├── config.py          # Конфігурація додатку
│   ├── database.py        # Налаштування бази даних
│   └── migrations.py      # Скрипт міграції БД
├── models/                # SQLAlchemy моделі
│   ├── contact.py         # Моделі контактів
│   └── gallery.py         # Моделі галереї
├── schemas/               # Pydantic схеми
│   ├── contact.py         # Схеми для контактів
│   └── gallery.py         # Схеми для галереї
├── api/                   # API endpoints
│   └── v1/
│       ├── api.py         # Головний роутер
│       └── endpoints/
│           ├── contact.py # Endpoints для контактів
│           └── gallery.py # Endpoints для галереї
└── services/              # Бізнес-логіка
    └── email_service.py   # Сервіс відправки email
```

## Встановлення та запуск

### Локальний запуск

1. Встановіть залежності:
```bash
pip install -r requirements.txt
```

2. Ініціалізуйте базу даних (створить нову базу з усіма таблицями):
```bash
python -m app.core.init_db
```

3. Запустіть сервер:
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### Docker

1. Зберіть образ:
```bash
docker-compose build
```

2. Запустіть контейнер:
```bash
docker-compose up
```

## API Endpoints

### Документація
- Swagger UI: http://localhost:8000/api/docs
- ReDoc: http://localhost:8000/api/redoc
- OpenAPI JSON: http://localhost:8000/api/openapi.json

### Endpoints

#### Contact Info
- `GET /api/contact-info` - Отримати контактну інформацію

#### Contact Form
- `POST /api/contact-form` - Відправити контактну форму

#### Gallery
- `GET /api/gallery-photo` - Отримати активні фото з галереї


## Налаштування

Налаштування знаходяться в `app/core/config.py` та можуть бути перевизначені через змінні оточення або `.env` файл.

## База даних

Проєкт використовує SQLite за замовчуванням. Для зміни бази даних встановіть змінну оточення `DATABASE_URL`.

### Створення нової бази даних

База даних автоматично створюється при запуску додатку. Для ручного створення таблиць:

```bash
python -m app.core.init_db
```

Це створить наступні таблиці:
- `contact_info` - контактна інформація
- `contact_form` - форми зворотного зв'язку
- `email_recipients` - отримувачі email
- `gallery_photo` - фото галереї

## Тестування

Проєкт містить набір тестів для перевірки функціональності API та моделей.

### Запуск тестів

```bash
# Запустити всі тести
pytest

# Запустити тести з покриттям коду
pytest --cov=app --cov-report=html

# Запустити конкретний тестовий файл
pytest tests/test_contact.py

# Запустити конкретний тест
pytest tests/test_contact.py::test_get_contact_info_success
```

### Структура тестів

- `tests/conftest.py` - конфігурація pytest та фікстури
- `tests/test_contact.py` - тести для контактних endpoints
- `tests/test_gallery.py` - тести для галереї endpoints
- `tests/test_models.py` - тести для моделей бази даних
- `tests/test_main.py` - тести для основних endpoints

Тести використовують in-memory SQLite базу даних для швидкого виконання.


