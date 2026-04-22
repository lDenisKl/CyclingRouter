# CyclingRouter

Веб-приложение с каталогом велосипедных маршрутов Ухты и окрестностей.  
Карточки маршрутов с пошаговыми фото, картами Яндекс, уровнями сложности и REST API.

![Python](https://img.shields.io/badge/Python-3.13-blue?logo=python)
![Flask](https://img.shields.io/badge/Flask-3.x-lightgrey?logo=flask)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-Supabase-336791?logo=postgresql)
![CI](https://github.com/lDenisKl/velRoute/actions/workflows/ci.yml/badge.svg)

---

## Стек технологий

| Слой | Технология |
|---|---|
| Backend | Python 3.13, Flask 3, SQLAlchemy 2 |
| Database | PostgreSQL (Supabase cloud) |
| API | REST JSON + Swagger UI (flasgger) |
| Templates | Jinja2, Bootstrap 4 |
| Tests | pytest, pytest-flask (18 тестов, без БД) |
| Deploy | Docker, docker-compose, Gunicorn |
| CI | GitHub Actions |

---

## Быстрый старт

```bash
# 1. Клонировать
git clone https://github.com/lDenisKl/velRoute.git
cd velRoute

# 2. Создать виртуальное окружение
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 3. Установить зависимости
pip install -r requirements.txt

# 4. Настроить БД
cp .env.example .env
# Вставить DATABASE_URL в .env (Supabase Session Pooler URI)

# 5. Запустить
flask --app wsgi run --debug
```

Сайт откроется на [http://localhost:5000](http://localhost:5000).

### Docker

```bash
docker compose up --build
```

---

## REST API

Базовый URL: `/api/v1/`

| Метод | Endpoint | Описание |
|---|---|---|
| GET | `/api/v1/groups/` | Все группы маршрутов |
| GET | `/api/v1/groups/<id>/routes/` | Маршруты группы |
| GET | `/api/v1/routes/<id>/` | Детали маршрута |

### Swagger UI

Интерактивная документация доступна по адресу:

```
http://localhost:5000/api/v1/docs/
```

### Пример ответа

```bash
curl http://localhost:5000/api/v1/groups/
```

```json
[
  {
    "id": 1,
    "title": "Ухта — Шудаяг",
    "description": "Маршруты в северном направлении",
    "img": "dir_1.jpg"
  }
]
```

---

## Тесты

```bash
# Без базы данных — только мокированные данные
pytest tests/ -v
```

18 тестов: unit (data layer) + integration (web routes + API endpoints).

---

## Структура проекта

```
velRoute/
├── app/
│   ├── __init__.py          # App factory (create_app)
│   ├── config.py            # Default / Testing / Production
│   ├── extensions.py        # SQLAlchemy, lazy init
│   ├── data/repository.py   # Data access layer, lazy-cache
│   ├── web/views.py         # Jinja2 blueprints
│   └── api/routes.py        # REST API blueprints
├── tests/                   # pytest suite
├── models.py                # SQLAlchemy ORM models
├── seed.py                  # DB seeder (standalone)
├── wsgi.py                  # WSGI entry point
├── Dockerfile
├── docker-compose.yml
└── .github/workflows/ci.yml
```

---

## База данных

5 таблиц PostgreSQL:

- **route_groups** — категории маршрутов, порядок хранится как JSON-массив
- **routes** — маршруты с метаданными (длина, сложность, тип покрытия)
- **route_content** — пошаговые фото и подписи
- **levels** — уровни сложности (1–4)
- **info_blocks** — статический контент страниц

Сброс и наполнение БД:

```bash
python seed.py
```

---

## Архитектурные решения

**App factory** — `create_app(config_name)` позволяет запускать приложение с разными конфигами (dev / test / prod) без глобального состояния.

**Lazy-cache** — `groups`, `levels`, `info_block` загружаются из БД при первом запросе и хранятся в памяти до перезапуска процесса. Per-request данные (`get_route`, `get_random_6_img`) используют отдельную сессию.

**Blueprints** — web и api разделены. API зарегистрирован под `/api/v1`, web — без префикса.

**Тесты без БД** — `TestingConfig` не создаёт SQLAlchemy-engine. Все функции репозитория подменяются через `monkeypatch` в `conftest.py`.
