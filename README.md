# python-labs

Лабораторные работы по Python.

## Лабораторная работа №2

Модульная структура проекта: пользовательский модуль, точка входа `main` и `requirements.txt`.

```
python-labs/
├── main.py
├── requirements.txt
├── .gitignore
├── core/
│   ├── __init__.py
│   └── processing.py
└── tests/
    └── test_processing.py
```

### Запуск

```bash
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

Ожидаемый вывод:

```
Result: EXAMPLE
```

### Тесты

```bash
python -m pytest
```
