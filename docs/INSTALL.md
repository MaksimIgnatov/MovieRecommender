# Инструкция по установке и запуску MovieRecommender

## Быстрая установка

### 1. Клонирование репозитория
```bash
git clone <repository-url>
cd MovieRecommender
```

### 2. Создание виртуального окружения
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

### 3. Установка зависимостей
```bash
pip install -r requirements.txt
```

### 4. Запуск демонстрации
```bash
python run_demo.py
```

## Подробная установка

### Системные требования
- Python 3.12 или выше
- 4GB+ RAM
- 1GB свободного места на диске
- Интернет-соединение (для загрузки данных)

### Установка Python
1. Скачайте Python с [python.org](https://www.python.org/downloads/)
2. Убедитесь, что Python добавлен в PATH
3. Проверьте версию: `python --version`

### Установка зависимостей
```bash
# Обновление pip
python -m pip install --upgrade pip

# Установка зависимостей
pip install -r requirements.txt

# Проверка установки
python -c "import pandas, sklearn, matplotlib, seaborn; print('Все зависимости установлены!')"
```

## Запуск системы

### Демонстрационный режим
```bash
python run_demo.py
```
Этот режим:
- Загружает данные MovieLens
- Создает визуализации
- Показывает рекомендации для нескольких пользователей
- Сохраняет результаты в папки `results/` и `plots/`

### Программный запуск
```bash
python main.py
```

### Запуск примеров
```bash
python examples.py
```

### Запуск тестов
```bash
python test_recommender.py
```

## Настройка

### Конфигурация
Отредактируйте файл `config.py` для изменения параметров:

```python
# Изменение количества рекомендаций
RECOMMENDATION_CONFIG = {
    'default_n_recommendations': 15,  # Было 10
}

# Изменение веса content-based подхода
CONTENT_CONFIG = {
    'content_weight': 0.7,  # Было 0.6
}
```

### Сценарии использования
```python
from main import MovieRecommender
from config import get_config

# Демонстрационный режим
config = get_config('demo')
recommender = MovieRecommender(config=config, scenario='demo')

# Продакшн режим
config = get_config('production')
recommender = MovieRecommender(config=config, scenario='production')

# Исследовательский режим
config = get_config('research')
recommender = MovieRecommender(config=config, scenario='research')
```

## Структура результатов

После запуска создаются следующие папки:

```
MovieRecommender/
├── data/                    # Данные MovieLens
│   └── ml-latest-small/
├── plots/                   # Графики и визуализации
│   ├── genre_distribution.png
│   ├── rating_distribution.png
│   ├── user_activity.png
│   ├── movie_popularity.png
│   └── summary_plot.png
├── results/                 # Результаты рекомендаций
│   ├── user_1_collaborative_recommendations.csv
│   ├── user_1_content_based_recommendations.csv
│   └── user_1_hybrid_recommendations.csv
└── movie_recommender.log    # Лог файл
```

## Устранение неполадок

### Ошибка "ModuleNotFoundError"
```bash
# Убедитесь, что виртуальное окружение активировано
# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate

# Переустановите зависимости
pip install -r requirements.txt
```

### Ошибка загрузки данных
```bash
# Проверьте интернет-соединение
# Удалите папку data и попробуйте снова
rm -rf data/
python run_demo.py
```

### Ошибка памяти
```bash
# Уменьшите количество пользователей в config.py
SCENARIOS = {
    'demo': {
        'n_users': 1,  # Было 3
    }
}
```

### Ошибка matplotlib
```bash
# Установите backend для matplotlib
pip install tkinter
# или
pip install PyQt5
```

## Производительность

### Оптимизация для больших данных
```python
# В config.py
PERFORMANCE_CONFIG = {
    'use_multiprocessing': True,
    'n_jobs': 4,  # Количество процессов
    'chunk_size': 500,  # Размер чанка
}
```

### Мониторинг использования памяти
```bash
# Windows
tasklist /fi "imagename eq python.exe"

# Linux/Mac
ps aux | grep python
```

## Поддержка

### Логирование
Логи сохраняются в файл `movie_recommender.log`:
```bash
tail -f movie_recommender.log
```

### Отладка
```python
# Включите подробное логирование
import logging
logging.basicConfig(level=logging.DEBUG)
```

### Сообщение об ошибках
При возникновении проблем:
1. Проверьте лог файл
2. Убедитесь, что все зависимости установлены
3. Проверьте версию Python
4. Создайте issue в репозитории

## Дополнительные возможности

### Интеграция с Jupyter
```python
# В Jupyter Notebook
%matplotlib inline
from main import MovieRecommender

recommender = MovieRecommender()
recommender.load_and_prepare_data()
recommender.create_visualizations()
```

### API для веб-приложения
```python
from main import MovieRecommender

class RecommendationAPI:
    def __init__(self):
        self.recommender = MovieRecommender()
        self.recommender.load_and_prepare_data()
    
    def get_recommendations(self, user_id, n=10):
        return self.recommender.get_recommendations(user_id, n)
```

### Экспорт в другие форматы
```python
# JSON
recommendations.to_json('recommendations.json', orient='records')

# Excel
recommendations.to_excel('recommendations.xlsx', index=False)
```
