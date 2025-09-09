# 🎬 MovieRecommender

<div align="center">

![MovieRecommender Logo](assets/image.png)

**Рекомендательная система фильмов на основе машинного обучения**

[![Python](https://img.shields.io/badge/Python-3.12+-blue.svg)](https://python.org)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Docker](https://img.shields.io/badge/Docker-Ready-2496ED.svg)](Dockerfile)
[![Status](https://img.shields.io/badge/Status-Production%20Ready-brightgreen.svg)]()

</div>

---

Рекомендательная система фильмов на основе пользовательских оценок и содержательных характеристик.

## Описание

MovieRecommender - это система рекомендаций фильмов, которая анализирует данные о предпочтениях пользователей и предлагает список фильмов, которые им могут понравиться. Система использует два основных подхода:

1. **Collaborative Filtering** - рекомендации на основе похожести пользователей и их оценок
2. **Content-Based Filtering** - рекомендации на основе жанров и характеристик фильмов

## Функционал

- 📊 Загрузка датасета фильмов (MovieLens)
- 🤝 Collaborative filtering (по похожести пользователей)
- 🎭 Content-based filtering (по жанрам и характеристикам)
- 🔍 Получение топ-10 рекомендаций для пользователя
- 📈 Визуализация популярных жанров и распределения оценок
- 💾 Сохранение результатов в CSV для анализа
- 🎯 Гибридный подход к рекомендациям

## Стек технологий

- **Python 3.12** - основной язык программирования
- **pandas** - работа с табличными данными
- **scikit-learn** - алгоритмы ближайших соседей, косинусное сходство
- **NumPy** - векторные вычисления
- **matplotlib/seaborn** - визуализация статистики
- **requests** - загрузка данных

## 🚀 Быстрый старт

### С Docker (Рекомендуется)

```bash
# Клонируйте репозиторий
git clone https://github.com/yourusername/MovieRecommender.git
cd MovieRecommender

# Запустите с Docker Compose
docker-compose up --build

# Или используйте скрипт
python docker_scripts.py compose
```

### Локальная установка

1. Клонируйте репозиторий:
```bash
git clone https://github.com/yourusername/MovieRecommender.git
cd MovieRecommender
```

2. Установите зависимости:
```bash
pip install -r requirements.txt
```

## 🐳 Docker команды

```bash
# Сборка образа
python docker_scripts.py build

# Запуск демонстрации
python docker_scripts.py run

# Запуск с docker-compose
python docker_scripts.py compose

# Запуск Jupyter notebook
python docker_scripts.py jupyter

# Запуск тестов
python docker_scripts.py test

# Очистка контейнеров
python docker_scripts.py clean
```

## Использование

### Быстрый старт

Запустите демонстрацию системы:
```bash
python main.py
```

### Программное использование

```python
from main import MovieRecommender

# Создаем экземпляр системы рекомендаций
recommender = MovieRecommender()

# Загружаем и подготавливаем данные
recommender.load_and_prepare_data()

# Получаем рекомендации для пользователя
collab_recs, content_recs, hybrid_recs = recommender.get_recommendations(user_id=1, n_recommendations=10)

# Создаем визуализации
recommender.create_visualizations()

# Анализируем предпочтения пользователя
recommender.analyze_user_preferences(user_id=1)
```

## Структура проекта

```
MovieRecommender/
├── main.py                          # Основной файл для запуска
├── data_loader.py                   # Загрузка и обработка данных
├── collaborative_filtering.py       # Collaborative filtering
├── content_based_filtering.py       # Content-based filtering
├── visualization.py                 # Визуализация данных
├── requirements.txt                 # Зависимости
├── docs/
│   └── README.md                   # Документация
├── data/                           # Данные MovieLens (создается автоматически)
├── plots/                          # Графики (создается автоматически)
└── results/                        # Результаты рекомендаций (создается автоматически)
```

## Алгоритмы

### Collaborative Filtering

1. **User-based подход**: Находит похожих пользователей на основе косинусного сходства их оценок
2. **KNN подход**: Использует алгоритм ближайших соседей для поиска похожих пользователей
3. **Предсказание оценок**: Вычисляет взвешенные средние оценки от похожих пользователей

### Content-Based Filtering

1. **Анализ жанров**: Создает профиль пользователя на основе предпочтений по жанрам
2. **TF-IDF векторизация**: Преобразует жанры в числовые признаки
3. **Косинусное сходство**: Находит похожие фильмы на основе жанровых характеристик

### Гибридный подход

Комбинирует результаты collaborative и content-based методов с настраиваемыми весами.

## Визуализации

Система создает следующие графики:

- 📊 Распределение фильмов по жанрам
- 📈 Распределение оценок пользователей
- 👥 Активность пользователей
- 🎬 Популярность фильмов
- 🎯 Предпочтения пользователей по жанрам
- 📋 Сводная статистика

## Результаты

Система сохраняет результаты в следующих форматах:

- **CSV файлы** с рекомендациями для каждого метода
- **PNG графики** с визуализациями данных
- **Консольный вывод** с подробной информацией

## Примеры использования

### Анализ предпочтений пользователя

```python
# Анализируем предпочтения пользователя по жанрам
user_preferences = content_model.get_user_preferences(user_id=1)
print("Предпочтения по жанрам:")
for genre, rating in user_preferences.items():
    print(f"{genre}: {rating:.2f}")
```

### Получение рекомендаций

```python
# Получаем рекомендации разными методами
collab_recs = collaborative_model.get_user_recommendations(user_id=1, n_recommendations=10)
content_recs = content_model.get_content_recommendations(user_id=1, n_recommendations=10)
hybrid_recs = content_model.get_hybrid_recommendations(user_id=1, n_recommendations=10)
```

## Настройка

Вы можете настроить различные параметры:

- `n_recommendations` - количество рекомендаций
- `n_similar` - количество похожих пользователей/фильмов
- `content_weight` - вес content-based подхода в гибридном методе
- `n_neighbors` - количество соседей в KNN

## Требования

- Python 3.12+
- 4GB+ RAM (для обработки данных MovieLens)
- Интернет-соединение (для загрузки данных)

## Лицензия

MIT License

## Автор

Разработано как pet-project для изучения рекомендательных систем.

## Контакты

Для вопросов и предложений создайте issue в репозитории.
