# КодиК Mobile

Это Python-приложение-оболочка на BeeWare/Toga. Оно открывает опубликованный Flask-сайт в мобильном WebView, поэтому интерфейс и функциональность совпадают с сайтом, а все данные сохраняются в той же серверной базе данных.

## Настройка адреса сервера

Откройте `src/kodik_mobile/settings.py` и замените:

```python
SERVER_URL = "https://YOUR-SERVER-DOMAIN.example.com"
```

на адрес вашего сервера, например:

```python
SERVER_URL = "https://kodik.mydomain.ru"
```

## APK для Android

На ПК с установленными Python 3.11+, Java JDK и Android SDK:

```bash
cd mobile_app
python -m venv .venv
. .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install briefcase
briefcase create android
briefcase build android
briefcase package android
```

После сборки APK будет в папке `mobile_app/build/kodik_mobile/android/gradle/app/build/outputs/apk/`.

## Запуск на iPhone

Вариант 1 — без App Store: откройте сайт в Safari → «Поделиться» → «На экран Домой». В сервер уже добавлен PWA-манифест, приложение будет запускаться с иконки.

Вариант 2 — нативная сборка iOS: нужен macOS, Xcode и Apple Developer аккаунт.

```bash
cd mobile_app
python -m venv .venv
. .venv/bin/activate
pip install briefcase
briefcase create iOS
briefcase build iOS
briefcase run iOS
briefcase package iOS
```

Для установки на реальный iPhone нужно подписать приложение в Xcode своим Apple Developer сертификатом.
