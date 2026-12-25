# Реализация API для кинотеатра

Ваша задача – создать API, возвращающий список фильмов в формате, описанном в openapi-файле, и позволяющий получить информацию об одном фильме.

Проверить результат работы API можно при помощи Postman. Запустите сервер на 127.0.0.1:8000 и воспользуйтесь тестами из файла `movies API.postman_collection.json`. В тестах предполагается, что в вашем API установлена пагинация и выводится по 50 элементов на странице.

## Запуск

Нужна база PostgreSQL с дампом из `docker_compose/simple_project/database_dump.sql`.

```text
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
```

В `.env` укажите `SECRET_KEY` и пароль базы. Затем:

```text
python manage.py migrate
python manage.py runserver 127.0.0.1:8000
```

Список фильмов: `http://127.0.0.1:8000/api/v1/movies/`
Один фильм: `http://127.0.0.1:8000/api/v1/movies/<uuid>/`
