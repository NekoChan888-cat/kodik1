# Развёртывание сервера КодиК

Сервер — это исходный Flask-сайт из архива, дополненный настройками production-запуска и PWA-файлами. Мобильное приложение открывает этот сервер, поэтому все действия пользователей сразу сохраняются в базе данных сервера.

## Локальный запуск

```bash
cd server
python -m venv .venv
. .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Откройте `http://127.0.0.1:5000`.

## Запуск на VPS через Docker

```bash
cd server
cp .env.example .env
# отредактируйте SECRET_KEY в .env или docker-compose.yml
docker compose up -d --build
```

Сайт будет доступен на `http://IP_СЕРВЕРА:8000`. Для телефона и WebView лучше подключить домен и HTTPS через Nginx/Caddy/Cloudflare.

## База данных

По умолчанию используется SQLite-файл `instance/platform.db`, который уже лежит в проекте. В Docker Compose папка `instance` подключена как volume, поэтому данные сохранятся между перезапусками контейнера.

Для PostgreSQL можно выставить переменную:

```bash
DATABASE_URL=postgresql+psycopg2://user:password@host:5432/dbname
```

и добавить драйвер `psycopg2-binary` в `requirements.txt`.

## PWA для iPhone и Android без APK

После публикации сайта с HTTPS:

- iPhone: Safari → открыть сайт → «Поделиться» → «На экран Домой».
- Android: Chrome → открыть сайт → меню ⋮ → «Установить приложение».

PWA использует тот же сервер и ту же БД.
