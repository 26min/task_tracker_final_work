# Task Tracker API

> Бэкенд-часть SPA-приложения для **трекера задач сотрудников**.  
> Проект позволяет вести учёт сотрудников и задач, отслеживать загруженность сотрудников и выявлять важные задачи, от которых зависят другие задачи в работе.

---

## 📋 Содержание

- [Функционал](#-функционал)
- [Стек технологий](#-стек-технологий)
- [Структура проекта](#-структура-проекта)
- [Установка и запуск локально](#-установка-и-запуск-локально)
- [Переменные окружения](#-переменные-окружения)
- [Тестирование](#-тестирование)
- [Качество кода](#-качество-кода)
- [CI/CD (GitHub Actions)](#-cicd-github-actions)
- [Деплой на сервер](#-деплой-на-сервер)
- [API Endpoints](#-api-endpoints)

---

## 🚀 Функционал

- **CRUD для сотрудников** (`Employee`).
- **CRUD для задач** (`Task`).
- **Специальные эндпоинты:**
  - `GET /api/tasks/busy_employees/` — список сотрудников, отсортированный по количеству активных задач.
  - `GET /api/tasks/important_tasks/` — важные задачи, не взятые в работу, но от которых зависят другие задачи в работе.
- **Валидация данных** (нельзя назначить задачу на себя и т.д.).
- **Пагинация и фильтрация** (DRF).
- **Авторизация и аутентификация** (JWT).
- **Автодокументация API** (Swagger / ReDoc).
- **Тесты** (покрытие 93%).
- **Docker + Docker Compose**.
- **CI/CD через GitHub Actions**.

---

## 🛠️ Стек технологий

| Технология | Назначение |
|---|---|
| **Python 3.13** | Язык программирования (совместим с 3.11) |
| **Django 6.1** | Веб-фреймворк |
| **Django REST Framework** | REST API |
| **PostgreSQL** | Реляционная база данных |
| **Django ORM** | Взаимодействие с БД |
| **Docker + Docker Compose** | Контейнеризация |
| **Nginx** | Веб-сервер и reverse proxy |
| **Gunicorn** | WSGI-сервер |
| **drf-spectacular** | Swagger / OpenAPI документация |
| **djangorestframework-simplejwt** | JWT-аутентификация |
| **flake8** | Проверка PEP 8 |
| **pytest / pytest-django** | Тестирование |
| **coverage** | Покрытие тестами |
| **GitHub Actions** | CI/CD |

---

## 📦 Структура проекта

```text
task_tracker_final_work/
├── .github/workflows/deploy.yml   # CI/CD pipeline
├── config/                        # настройки Django
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── tasks/                         # приложение задач и сотрудников
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── admin.py
│   ├── tests.py
│   └── migrations/
├── Dockerfile
├── docker-compose.yml
├── nginx.conf
├── requirements.txt
├── .env.template
├── manage.py
└── README.md


Установка и запуск локально
1. Клонирование репозитория

git clone https://github.com/26min/task_tracker_final_work.git
cd task_tracker_final_work

2. Создание .env
Скопируй .env.template в .env и заполни:

env
SECRET_KEY=django-insecure-твой-ключ
DEBUG=True
POSTGRES_DB=task_tracker_db
POSTGRES_USER=task_user
POSTGRES_PASSWORD=task_password
DB_HOST=db
DB_PORT=5432

3. Запуск через Docker Compose
docker compose up -d --build

4. Применение миграций
docker compose exec web python manage.py migrate

5. Создание суперпользователя (для админки)
docker compose exec web python manage.py createsuperuser

6. Доступ к приложению
Сервис	URL
Swagger UI	http://localhost/api/docs/
ReDoc	http://localhost/api/redoc/
Админка	http://localhost/admin/


Переменные окружения
Все секреты вынесены в .env. Пример — в .env.template.

Переменная	Описание
SECRET_KEY -	Секретный ключ Django
DEBUG -	Режим отладки (True / False)
POSTGRES_DB -	Имя базы данных
POSTGRES_USER -	Пользователь PostgreSQL
POSTGRES_PASSWORD -	Пароль PostgreSQL
DB_HOST - Хост базы данных (db для Docker, localhost для локального запуска)
DB_PORT	- Порт PostgreSQL

Тестирование
docker compose exec web python manage.py test

Проверка покрытия:
docker compose exec web coverage run --source='.' manage.py test
docker compose exec web coverage report
Покрытие тестами: 93%

Качество кода
flake8 .


Все файлы соответствуют PEP 8.

CI/CD (GitHub Actions)
Pipeline запускается при push в main или develop и состоит из трёх этапов:

test — установка зависимостей, flake8, запуск тестов.

build — сборка Docker-образов (docker compose build).

deploy — деплой на удалённый сервер по SSH:

git pull
docker compose down
docker compose up -d --build
python manage.py migrate

Секреты GitHub Actions
В настройках репозитория (Settings → Secrets and variables → Actions) должны быть заданы:

Секрет -	Описание
SECRET_KEY -	Django SECRET_KEY
SSH_HOST -	Публичный IP сервера
SSH_USER -	Имя пользователя на сервере
SSH_PRIVATE_KEY	- Приватный SSH-ключ для деплоя

Деплой на сервер
Сервер развёрнут в Yandex Cloud (Ubuntu 24.04).
На сервере установлены:
Docker
Docker Compose
Git

Проект находится в /home/shwsc/task_tracker_final_work.

После пуша в main GitHub Actions автоматически деплоит проект на сервер.

Адрес приложения:
http://84.201.170.180/api/docs/

API Endpoints
Метод -	URL	Описание
GET	/api/employees/ -	Список сотрудников
POST	/api/employees/	- Создать сотрудника
GET	/api/employees/{id}/ -	Детали сотрудника
PUT/PATCH	/api/employees/{id}/ - Обновить сотрудника
DELETE	/api/employees/{id}/ -	Удалить сотрудника
GET	/api/tasks/ -Список задач
POST	/api/tasks/ -Создать задачу
GET	/api/tasks/{id}/ - Детали задачи
PUT/PATCH	/api/tasks/{id}/ - Обновить задачу
DELETE	/api/tasks/{id}/ - Удалить задачу
GET	/api/tasks/busy_employees/ - Занятые сотрудники
GET	/api/tasks/important_tasks/ - Важные задачи


Лицензия
Проект выполнен в учебных целях в рамках дипломной работы.

