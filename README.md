# my-fastapi-project

Репозиторий содержит два независимых микросервиса, реализованных на FastAPI:
- **TODO Service** — CRUD-сервис для управления списком задач
- **Short URL Service** — сервис сокращения URL

Оба сервиса используют **SQLite** для хранения данных, автоматически создают таблицы при запуске  
и упакованы в **Docker-контейнеры** с использованием именованных Docker-томов.

---

## Структура проекта

```
my-fastapi-project/
├── README.md
├── shorturl_app
│   ├── database.py
│   ├── Dockerfile
│   ├── local_data
│   │   └── app.db
│   ├── main.py
│   ├── models.py
│   ├── requirements.txt
│   └── schemas.py
└── todo_app
    ├── database.py
    ├── Dockerfile
    ├── local_data
    │   └── app.db
    ├── main.py
    ├── models.py
    ├── requirements.txt
    └── schemas.py
```

---

## TODO Service

### Описание
Сервис для управления списком задач с поддержкой CRUD-операций.

### Эндпоинты
- `POST /items` — создание задачи
- `GET /items` — получение списка задач
- `GET /items/{item_id}` — получение задачи по ID
- `PUT /items/{item_id}` — обновление задачи
- `DELETE /items/{item_id}` — удаление задачи

Автоматическая документация доступна по адресу:  
`/docs`

---

### Запуск TODO Service через Docker (рекомендуется)

```bash
docker volume create todo_data

docker run -d \
  -p 8000:80 \
  -v todo_data:/app/data \
  aoladiy/todo-service:latest
```

После запуска:
- API: http://localhost:8000
- Docs: http://localhost:8000/docs

---

### Локальный запуск TODO Service (без Docker)

Из директории `todo_app/`:

```bash
DATA_DIR=local_data uvicorn main:app --port 8000
```

---

## Short URL Service

### Описание
Сервис для создания коротких ссылок и перенаправления на исходные URL.

### Эндпоинты
- `POST /shorten` — создание короткой ссылки
- `GET /{short_id}` — редирект на исходный URL
- `GET /stats/{short_id}` — получение информации о ссылке

Автоматическая документация доступна по адресу:  
`/docs`

---

### Запуск Short URL Service через Docker (рекомендуется)

```bash
docker volume create shorturl_data

docker run -d \
  -p 8001:80 \
  -v shorturl_data:/app/data \
  aoladiy/shorturl-service:latest
```

После запуска:
- API: http://localhost:8001
- Docs: http://localhost:8001/docs

---

### Локальный запуск Short URL Service (без Docker)

Из директории `shorturl_app/`:

```bash
DATA_DIR=local_data uvicorn main:app --port 8001
```

---

## Используемые технологии

- Python
- FastAPI
- SQLite
- SQLAlchemy
- Docker
- Uvicorn

---

## Docker Hub

Опубликованные Docker-образы:
- `aoladiy/todo-service:latest`
- `aoladiy/shorturl-service:latest`

---

## Примечания

- Для хранения данных используются **именованные Docker-тома**
- Данные сохраняются после перезапуска контейнеров
- Таблицы в SQLite создаются автоматически при старте сервисов
- Каждый сервис является отдельным FastAPI-приложением
