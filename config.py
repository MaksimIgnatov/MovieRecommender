"""
Конфигурация системы рекомендаций MovieRecommender
"""

# Настройки данных
DATA_CONFIG = {
    'data_dir': 'data',
    'dataset_url': 'https://files.grouplens.org/datasets/movielens/ml-latest-small.zip',
    'min_ratings_per_user': 5,  # Минимальное количество оценок на пользователя
    'min_ratings_per_movie': 3,  # Минимальное количество оценок на фильм
}

# Настройки Collaborative Filtering
COLLABORATIVE_CONFIG = {
    'n_similar_users': 10,  # Количество похожих пользователей
    'min_similarity': 0.1,  # Минимальное сходство
    'knn_neighbors': 5,  # Количество соседей в KNN
    'similarity_metric': 'cosine',  # Метрика сходства
}

# Настройки Content-Based Filtering
CONTENT_CONFIG = {
    'tfidf_max_features': 1000,  # Максимальное количество признаков TF-IDF
    'tfidf_ngram_range': (1, 2),  # Диапазон n-грамм
    'min_genre_count': 2,  # Минимальное количество фильмов в жанре
    'content_weight': 0.6,  # Вес content-based подхода в гибридном методе
}

# Настройки рекомендаций
RECOMMENDATION_CONFIG = {
    'default_n_recommendations': 10,  # Количество рекомендаций по умолчанию
    'max_recommendations': 50,  # Максимальное количество рекомендаций
    'min_predicted_rating': 2.0,  # Минимальная предсказанная оценка
    'exclude_rated_movies': True,  # Исключать уже оцененные фильмы
}

# Настройки визуализации
VISUALIZATION_CONFIG = {
    'output_dir': 'plots',
    'figure_size': (12, 8),  # Размер графиков
    'dpi': 300,  # Разрешение графиков
    'style': 'seaborn-v0_8',  # Стиль matplotlib
    'color_palette': 'husl',  # Палитра цветов seaborn
    'top_n_genres': 15,  # Количество топ жанров для отображения
    'top_n_movies': 20,  # Количество топ фильмов для отображения
}

# Настройки сохранения результатов
OUTPUT_CONFIG = {
    'results_dir': 'results',
    'save_format': 'csv',  # Формат сохранения (csv, json, pickle)
    'encoding': 'utf-8',  # Кодировка файлов
    'include_metadata': True,  # Включать метаданные в результаты
}

# Настройки логирования
LOGGING_CONFIG = {
    'level': 'INFO',  # Уровень логирования
    'format': '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    'log_file': 'movie_recommender.log',
    'max_file_size': 10 * 1024 * 1024,  # 10MB
    'backup_count': 5,
}

# Настройки производительности
PERFORMANCE_CONFIG = {
    'use_multiprocessing': True,  # Использовать многопроцессорность
    'n_jobs': -1,  # Количество процессов (-1 = все доступные)
    'chunk_size': 1000,  # Размер чанка для обработки
    'memory_limit': 4 * 1024 * 1024 * 1024,  # 4GB лимит памяти
}

# Настройки валидации
VALIDATION_CONFIG = {
    'test_size': 0.2,  # Размер тестовой выборки
    'random_state': 42,  # Случайное состояние
    'cv_folds': 5,  # Количество фолдов для кросс-валидации
    'scoring_metric': 'rmse',  # Метрика оценки
}

# Настройки для разных сценариев использования
SCENARIOS = {
    'demo': {
        'n_users': 3,  # Количество пользователей для демо
        'n_recommendations': 5,  # Количество рекомендаций для демо
        'create_visualizations': True,
        'save_results': True,
    },
    'production': {
        'n_users': None,  # Все пользователи
        'n_recommendations': 10,
        'create_visualizations': False,
        'save_results': True,
    },
    'research': {
        'n_users': None,
        'n_recommendations': 20,
        'create_visualizations': True,
        'save_results': True,
        'detailed_analysis': True,
    }
}

# Настройки по умолчанию
DEFAULT_CONFIG = {
    'scenario': 'demo',
    'user_id': None,  # ID пользователя (None = случайный)
    'verbose': True,  # Подробный вывод
    'save_plots': True,  # Сохранять графики
    'save_recommendations': True,  # Сохранять рекомендации
}

# Функция для получения конфигурации
def get_config(scenario='demo'):
    """Возвращает конфигурацию для указанного сценария"""
    config = {
        'data': DATA_CONFIG,
        'collaborative': COLLABORATIVE_CONFIG,
        'content': CONTENT_CONFIG,
        'recommendations': RECOMMENDATION_CONFIG,
        'visualization': VISUALIZATION_CONFIG,
        'output': OUTPUT_CONFIG,
        'logging': LOGGING_CONFIG,
        'performance': PERFORMANCE_CONFIG,
        'validation': VALIDATION_CONFIG,
        'scenario': SCENARIOS.get(scenario, SCENARIOS['demo']),
        'default': DEFAULT_CONFIG
    }
    return config

# Функция для обновления конфигурации
def update_config(config_dict, scenario='demo'):
    """Обновляет конфигурацию пользовательскими настройками"""
    config = get_config(scenario)
    
    for section, values in config_dict.items():
        if section in config:
            config[section].update(values)
        else:
            config[section] = values
    
    return config

# Функция для валидации конфигурации
def validate_config(config):
    """Проверяет корректность конфигурации"""
    errors = []
    
    # Проверяем обязательные параметры
    required_sections = ['data', 'collaborative', 'content', 'recommendations']
    for section in required_sections:
        if section not in config:
            errors.append(f"Отсутствует секция конфигурации: {section}")
    
    # Проверяем значения параметров
    if 'recommendations' in config:
        rec_config = config['recommendations']
        if rec_config.get('default_n_recommendations', 0) <= 0:
            errors.append("default_n_recommendations должно быть больше 0")
        
        if rec_config.get('max_recommendations', 0) < rec_config.get('default_n_recommendations', 0):
            errors.append("max_recommendations должно быть >= default_n_recommendations")
    
    if 'content' in config:
        content_config = config['content']
        if not 0 <= content_config.get('content_weight', 0.5) <= 1:
            errors.append("content_weight должно быть между 0 и 1")
    
    if errors:
        raise ValueError(f"Ошибки в конфигурации: {'; '.join(errors)}")
    
    return True

# Пример использования
if __name__ == "__main__":
    # Получаем конфигурацию по умолчанию
    config = get_config('demo')
    print("Конфигурация для демо:")
    print(f"Количество рекомендаций: {config['recommendations']['default_n_recommendations']}")
    print(f"Вес content-based: {config['content']['content_weight']}")
    
    # Обновляем конфигурацию
    custom_config = update_config({
        'recommendations': {'default_n_recommendations': 15},
        'content': {'content_weight': 0.7}
    })
    
    print("\nОбновленная конфигурация:")
    print(f"Количество рекомендаций: {custom_config['recommendations']['default_n_recommendations']}")
    print(f"Вес content-based: {custom_config['content']['content_weight']}")
    
    # Валидируем конфигурацию
    try:
        validate_config(custom_config)
        print("\nКонфигурация корректна!")
    except ValueError as e:
        print(f"\nОшибка в конфигурации: {e}")
