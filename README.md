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

## 🌟 Особенности

- 🤖 **Два алгоритма рекомендаций**: Collaborative Filtering и Content-Based Filtering
- 🎯 **Гибридный подход**: Комбинация методов для лучших результатов
- 📊 **Богатая визуализация**: Графики предпочтений и статистики
- 🐳 **Docker Ready**: Готов к развертыванию в контейнерах
- ⚡ **Быстрый старт**: Запуск одной командой
- 🔧 **Гибкая настройка**: Множество параметров конфигурации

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

```bash
# Установите зависимости
pip install -r requirements.txt

# Запустите демонстрацию
python run_demo.py
```

## 📈 Результаты

Система создает:

- 🎬 **Топ-10 рекомендаций** для каждого пользователя
- 📊 **Визуализации** предпочтений и статистики
- 📁 **CSV файлы** с детальными результатами
- 📈 **Графики** для анализа данных

## 🛠 Технологии

<div align="center">

| Технология | Описание |
|------------|----------|
| ![Python](https://img.shields.io/badge/Python-3.12+-3776AB?style=flat&logo=python&logoColor=white) | Основной язык программирования |
| ![Pandas](https://img.shields.io/badge/Pandas-2.0+-150458?style=flat&logo=pandas&logoColor=white) | Обработка данных |
| ![Scikit-learn](https://img.shields.io/badge/Scikit--learn-1.3+-F7931E?style=flat&logo=scikit-learn&logoColor=white) | Машинное обучение |
| ![Matplotlib](https://img.shields.io/badge/Matplotlib-3.7+-11557c?style=flat&logo=matplotlib&logoColor=white) | Визуализация |
| ![Docker](https://img.shields.io/badge/Docker-2496ED?style=flat&logo=docker&logoColor=white) | Контейнеризация |

</div>

## 📊 Алгоритмы

### Collaborative Filtering
- **User-based**: Поиск похожих пользователей
- **KNN**: Алгоритм k-ближайших соседей
- **Косинусное сходство**: Метрика похожести

### Content-Based Filtering
- **TF-IDF**: Векторизация жанров
- **Анализ предпочтений**: Профилирование пользователей
- **Косинусное сходство**: Поиск похожих фильмов

### Гибридный подход
- **Взвешенная комбинация** методов
- **Настраиваемые веса** для разных подходов
- **Оптимизация качества** рекомендаций

## 🎯 Использование

### Базовое использование

```python
from main import MovieRecommender

# Создаем систему рекомендаций
recommender = MovieRecommender()

# Загружаем данные
recommender.load_and_prepare_data()

# Получаем рекомендации
collab_recs, content_recs, hybrid_recs = recommender.get_recommendations(user_id=1)

# Создаем визуализации
recommender.create_visualizations()
```

### Docker команды

```bash
# Сборка образа
python docker_scripts.py build

# Запуск демонстрации
python docker_scripts.py run

# Запуск Jupyter
python docker_scripts.py jupyter

# Запуск тестов
python docker_scripts.py test
```

## 📁 Структура проекта

```
MovieRecommender/
├── 🐳 Docker файлы
│   ├── Dockerfile
│   ├── docker-compose.yml
│   └── docker_scripts.py
├── 🐍 Python модули
│   ├── main.py                    # Основная система
│   ├── data_loader.py             # Загрузка данных
│   ├── collaborative_filtering.py # Collaborative алгоритмы
│   ├── content_based_filtering.py # Content-based алгоритмы
│   ├── visualization.py           # Визуализация
│   └── config.py                  # Конфигурация
├── 📚 Документация
│   ├── README.md
│   ├── INSTALL.md
│   └── COVER.md
├── 🧪 Тестирование
│   ├── test_recommender.py
│   └── examples.py
└── 🎨 Ресурсы
    └── assets/image.png           # Логотип проекта
```

## 🎨 Скриншоты

<div align="center">

### Визуализация жанров
![Genre Distribution](plots/genre_distribution.png)

### Анализ оценок
![Rating Analysis](plots/rating_distribution.png)

### Рекомендации пользователя
![User Recommendations](plots/user_preferences.png)

</div>

## 🤝 Вклад в проект

Мы приветствуем вклад в развитие проекта! 

1. **Fork** репозитория
2. Создайте **feature branch** (`git checkout -b feature/AmazingFeature`)
3. **Commit** изменения (`git commit -m 'Add some AmazingFeature'`)
4. **Push** в branch (`git push origin feature/AmazingFeature`)
5. Откройте **Pull Request**

## 📄 Лицензия

Этот проект распространяется под лицензией MIT. См. файл [LICENSE](LICENSE) для подробностей.

## 👨‍💻 Автор

**Maxim** - *Pet Project*

- GitHub: [@yourusername](https://github.com/yourusername)
- LinkedIn: [Your LinkedIn](https://linkedin.com/in/yourprofile)

## 🙏 Благодарности

- [MovieLens](https://grouplens.org/datasets/movielens/) за предоставление данных
- [scikit-learn](https://scikit-learn.org/) за алгоритмы машинного обучения
- [pandas](https://pandas.pydata.org/) за обработку данных
- [matplotlib](https://matplotlib.org/) за визуализацию

---

<div align="center">

**⭐ Если проект понравился, поставьте звезду! ⭐**

[![GitHub stars](https://img.shields.io/github/stars/yourusername/MovieRecommender?style=social)](https://github.com/yourusername/MovieRecommender)

</div>
