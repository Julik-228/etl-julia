# ETL-Julia Pipeline

Простой и гибкий ETL pipeline для загрузки, трансформации и выгрузки данных в БД. 

## Возможности

- 🔄 Загрузка данных из Google Drive или по прямой ссылке
- 📊 Автоматическое приведение типов данных (числа, даты, категории)
- 💾 Сохранение в промежуточные форматы (CSV, Parquet)
- 🗃️ Выгрузка в БД (PostgreSQL или SQLite)
- 🔒 Безопасная работа с учетными данными
- 🚀 Простой CLI-интерфейс

## Установка

1. Клонируйте репозиторий:
```bash
git clone https://github.com/Julik-228/etl-julia.git
cd etl-julia
```

2. Создайте и активируйте виртуальное окружение:
```bash
python -m venv .venv
# Windows PowerShell:
.\.venv\Scripts\Activate.ps1
# Linux/MacOS:
source .venv/bin/activate
```

3. Установите зависимости:
```bash
pip install -r requirements.txt
```

## Использование

Pipeline состоит из трех этапов:

### 1. Extract (Загрузка)

Загружает данные из источника и сохраняет в `data/raw/raw.csv`.

```bash
# Загрузка из Google Drive
python main.py run extract --file-id abcd1234

# ИЛИ загрузка по прямой ссылке
python main.py run extract --url https://example.com/data.csv
```

### 2. Transform (Трансформация)

Приводит типы данных и сохраняет в `data/processed/rcsb_dataset.parquet`.

```bash
# Трансформация из data/raw/raw.csv
python main.py run transform

# ИЛИ указать свой CSV
python main.py run transform --csv-path path/to/my.csv
```

### 3. Load (Загрузка в БД)

Загружает данные в БД (PostgreSQL или SQLite).

```bash
# Загрузка в локальный SQLite (по умолчанию)
python main.py run load --table-name my_table

# Загрузка в PostgreSQL (требуются credentials)
python main.py run load \
    --table-name my_table \
    --creds-db path/to/creds.db \
    --max-rows 100
```

### Полный Pipeline

Запуск всех этапов последовательно:

```bash
# Полный цикл с загрузкой в SQLite
python main.py run all \
    --file-id abcd1234 \
    --table-name my_table

# Полный цикл с загрузкой в PostgreSQL
python main.py run all \
    --file-id abcd1234 \
    --table-name my_table \
    --creds-db creds.db
```

## Структура Данных

```
data/
├── raw/         # Сырые CSV-файлы
└── processed/   # Обработанные parquet-файлы
```

## Безопасность

- ⚠️ Файл с учетными данными (`creds.db`) не включается в репозиторий
- 🔒 Учетные данные никогда не выводятся в логи
- ♻️ Автоматический fallback на SQLite при проблемах с PostgreSQL
- 🛡️ Ограничение на количество загружаемых строк (max 100)

## Помощь

Подробная справка по командам:

```bash
# Общая справка
python main.py --help

# Справка по команде run
python main.py run --help
```

## Разработка

1. Установите зависимости для разработки:
```bash
pip install -r requirements_dev.txt  # если есть
```

2. Запустите тесты:
```bash
pytest
```

## Лицензия

MIT License (см. файл LICENSE)

![PyPI version](https://img.shields.io/pypi/v/etl-julia.svg)
[![Documentation Status](https://readthedocs.org/projects/etl-julia/badge/?version=latest)](https://etl-julia.readthedocs.io/en/latest/?version=latest)

CLI Tools for DataEngineerining

* PyPI package: https://pypi.org/project/etl-julia/
* Free software: MIT License
* Documentation: https://etl-julia.readthedocs.io.

## Features

* TODO

## Credits

This package was created with [Cookiecutter](https://github.com/audreyfeldroy/cookiecutter) and the [audreyfeldroy/cookiecutter-pypackage](https://github.com/audreyfeldroy/cookiecutter-pypackage) project template.
