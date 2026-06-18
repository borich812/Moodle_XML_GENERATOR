# Moodle XML Generator

Веб-приложение для генерации тестовых вопросов в формате **Moodle XML** на основе текста лекции. Проект создан для дипломной работы по теме frontend-разработки приложения с использованием больших языковых моделей.

## Что делает приложение

- принимает текст лекции и параметры генерации;
- формирует вопросы для импорта в Moodle;
- поддерживает типы вопросов: один правильный ответ, несколько ответов, сопоставление, верно/неверно;
- показывает XML в интерфейсе и позволяет скачать файл `moodle_questions.xml`;
- сохраняет историю генераций для авторизованных пользователей;
- содержит демо-режим без API-ключа, чтобы проект можно было показать на развернутом сайте.

## Скриншот интерфейса

После запуска откройте `http://127.0.0.1:8000/`. Главная страница содержит форму генерации, предпросмотр XML, кнопку копирования и скачивания файла.

## Архитектура

![Архитектура приложения](docs/diagrams/architecture.png)

## Пользовательский сценарий

![Пользовательский сценарий](docs/diagrams/user_flow.png)

## ER-диаграмма

![ER-диаграмма](docs/diagrams/erd.png)

## Технологический стек

| Компонент | Технология |
|---|---|
| Frontend | HTML, CSS, JavaScript, Django Templates |
| Backend | Python, Django |
| База данных | SQLite локально, PostgreSQL при деплое |
| Генерация | OpenAI-compatible API или демо-режим |
| Деплой | Render / Railway / любой WSGI-хостинг |

## Локальный запуск

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

На macOS/Linux вместо `venv\Scripts\activate` используйте:

```bash
source venv/bin/activate
```

## Переменные окружения

Секреты не хранятся в коде. Для подключения реальной языковой модели заполните `.env` или переменные на хостинге:

```env
DJANGO_SECRET_KEY=replace-me
DEBUG=False
ALLOWED_HOSTS=your-domain.onrender.com,localhost,127.0.0.1
CSRF_TRUSTED_ORIGINS=https://your-domain.onrender.com
OPENAI_API_KEY=your-api-key
OPENAI_BASE_URL=https://api.openai.com/v1
DEFAULT_AI_MODEL=gpt-5.5
```

Если `OPENAI_API_KEY` пустой, приложение использует встроенный демо-генератор. Это удобно для защиты: сайт работает даже без оплаченного API.

## Деплой на Render

1. Загрузите проект в GitHub.
2. Убедитесь, что в репозитории есть `requirements.txt`, `render.yaml`, `Procfile` и `.gitignore`.
3. В Render выберите **New → Web Service** и подключите репозиторий.
4. В переменных окружения укажите `DEBUG=False`, `ALLOWED_HOSTS`, `CSRF_TRUSTED_ORIGINS`, `DJANGO_SECRET_KEY`, при необходимости `OPENAI_API_KEY`.
5. Команда сборки и запуска уже прописана в `render.yaml`.
6. После деплоя откройте URL сервиса и проверьте `/admin/`.

## Деплой на Railway

1. Загрузите проект в GitHub.
2. В Railway создайте новый проект из GitHub-репозитория.
3. В Variables добавьте `DJANGO_SECRET_KEY`, `DEBUG=False`, `ALLOWED_HOSTS`, `CSRF_TRUSTED_ORIGINS` и при необходимости `OPENAI_API_KEY`.
4. Railway использует `railway.json` и `Procfile` для запуска.
5. В разделе Networking сгенерируйте публичный домен.

## Проверка

```bash
python manage.py test
python manage.py check --deploy
```

## Что показывать на защите

1. Открыть опубликованный сайт.
2. Вставить короткий текст лекции.
3. Выбрать количество вопросов, сложность, тип и модель.
4. Нажать «Сгенерировать XML».
5. Показать предпросмотр XML и скачать файл.
6. Открыть Django Admin и показать историю генераций.
7. Открыть README на GitHub: там есть описание, стек и диаграммы.

## Дальнейшее развитие

- полноценная XML-валидация по требованиям Moodle;
- визуальный предпросмотр вопросов без XML-разметки;
- личный кабинет пользователя;
- поддержка дополнительных типов вопросов Moodle;
- экспорт статистики генераций.
