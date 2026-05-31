# Demo App — Docker Compose (Frontend + Backend + DB)

## Структура проекта

```
project/
├── docker-compose.yml       # оркестрация сервисов
├── frontend/
│   ├── Dockerfile           # nginx образ
│   ├── nginx/default.conf   # конфиг nginx + reverse proxy
│   └── dist/index.html      # статический фронтенд
└── backend/
    ├── Dockerfile           # python образ
    ├── requirements.txt     # зависимости
    └── main.py              # FastAPI приложение
```

## Запуск

```bash
# Первый запуск (собирает образы)
docker compose up --build

# В фоне
docker compose up -d --build

# Остановить
docker compose down

# Остановить и удалить данные БД
docker compose down -v
```

## После запуска

Открыть в браузере: http://localhost

## API эндпоинты

| Метод  | URL              | Описание              |
|--------|------------------|-----------------------|
| GET    | /health          | Проверка состояния    |
| GET    | /api/items       | Список элементов      |
| POST   | /api/items       | Создать элемент       |
| DELETE | /api/items/{id}  | Удалить элемент       |

