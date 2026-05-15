# КодиК: сервер + мобильное приложение

В пакете две части:

- `server/` — Flask-сайт КодиК с текущей базой `instance/platform.db`, PWA-манифестом и production-запуском через Gunicorn/Docker.
- `mobile_app/` — Python-мобильное приложение на BeeWare/Toga. Оно открывает опубликованный сайт в WebView, поэтому интерфейс и функционал совпадают с сайтом: карта, библиотека, задания, чат, песочница, ранги, магазин, роли ученик/учитель/админ/родитель.

## Порядок запуска

1. Разверните `server/` на VPS/Render/Railway или локально.
2. Убедитесь, что сайт доступен по HTTPS-домену.
3. В `mobile_app/src/kodik_mobile/settings.py` замените `SERVER_URL` на домен сервера.
4. Соберите APK через Briefcase или GitHub Actions.
5. Для iPhone используйте PWA-установку через Safari или соберите iOS-приложение на macOS/Xcode.

Подробные инструкции: `server/README_DEPLOY.md` и `mobile_app/README.md`.
