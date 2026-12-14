# API Auto-tests for Memes Service

Автотесты для учебного REST API сервиса мемов, написанные на Python с использованием `pytest`, 
`requests`, `jsonschema` и `Allure`.

## Стек технологий
* **Python 3.10+**
* **pytest** — запуск тестов, параметризация и фикстуры
* **requests** — отправка HTTP-запросов
* **jsonschema** — валидация структуры JSON-ответов
* **allure-pytest** — формирование отчётов о прогоне

## Структура проекта

```text
api_testing_project/
├── endpoints/                 # Endpoint Object Model
│   ├── authorization.py       # POST /authorize, GET /authorize/<token>
│   ├── base_endpoint.py       # Базовый класс: заголовки, парсинг JSON, общие ассерты
│   ├── create_a_meme.py       # POST /meme
│   ├── delete_a_meme.py       # DELETE /meme/<id>
│   ├── get_a_meme.py          # GET /meme/<id>
│   ├── get_all_memes.py       # GET /meme
│   └── update_a_meme.py       # PUT /meme/<id>
├── schemas/                   # JSON-схемы для валидации ответов API
│   └── meme_schemas.py
├── test_data/                 # Тестовые данные и параметризованные наборы
│   └── meme_data.py
├── tests/                     # Тестовые сценарии (позитивные, негативные и проверки безопасности)
│   ├── test_authorization.py
│   ├── test_create_a_meme.py
│   ├── test_delete_a_meme.py
│   ├── test_get_a_meme.py
│   ├── test_get_all_memes.py
│   └── test_update_a_meme.py
├── .gitignore                 # Исключения для Git (venv, кэш, отчёты)
├── conftest.py                # Фикстуры для инициализации эндпоинтов, токена и очистки данных
├── pytest.ini                 # Настройки pytest и регистрация кастомных маркеров
├── README.md                  # Документация проекта
└── requirements.txt           # Зависимости проекта
```

## Установка и запуск

1. **Клонируйте репозиторий и перейдите в папку проекта:**
   ```bash
   git clone <url-репозитория>
   cd <папка-проекта>
   ```

2. **Создайте и активируйте виртуальное окружение:**
   ```bash
   python -m venv .venv
   # Windows:
   .venv\Scripts\activate
   # Linux / macOS:
   source .venv/bin/activate
   ```

3. **Установите зависимости:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Запустите тесты:**
  * **Все тесты:**
     ```bash
     pytest -v -rx
     ```
   * **Только негативные тесты:**
     ```bash
     pytest -m negative -v
     ```
   * **Все тесты, кроме негативных:**
     ```bash
     pytest -m "not negative" -v
     ```

## Генерация отчёта Allure

Запуск тестов с сохранением результатов для Allure:
```bash
  pytest --alluredir=allure-results
```

Открыть сформированный отчёт в браузере (требуется установленный Allure CLI):
```bash
  allure serve allure-results
```

## Особенности реализации
* **Изоляция данных:** каждый тест, требующий существующий мем, создаёт собственный объект через фикстуру и удаляет 
его, не засоряя общую базу.
* **Известные дефекты стенда (`xfail`):** `PUT /meme/<id>` возвращает поле `id` в виде строки вместо 
числа (`int`), что также влияет на общую выдачу `GET /meme`. Соответствующие проверки помечены декоратором 
`@pytest.mark.xfail`.