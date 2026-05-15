#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/../server"

if [ ! -f .env ]; then
  cp .env.example .env
  echo "Создан server/.env — замените SECRET_KEY перед production-запуском."
fi

docker compose up -d --build

echo "КодиК запущен. Проверьте: http://<IP_СЕРВЕРА>:8000"
