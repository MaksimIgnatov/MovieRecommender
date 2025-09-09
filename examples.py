"""
Примеры использования системы рекомендаций MovieRecommender
"""
from main import MovieRecommender
import pandas as pd


def example_basic_usage():
    """Базовый пример использования"""
    print("=== Базовый пример использования ===")
    
    # Создаем экземпляр системы
    recommender = MovieRecommender()
    
    # Загружаем данные
    recommender.load_and_prepare_data()
    
    # Получаем рекомендации для пользователя 1
    user_id = 1
    collab_recs, content_recs, hybrid_recs = recommender.get_recommendations(user_id, 5)
    
    print(f"Рекомендации для пользователя {user_id}:")
    print("\nCollaborative Filtering:")
    print(collab_recs[['title', 'predicted_rating']].head())
    
    print("\nContent-Based Filtering:")
    print(content_recs[['title', 'score']].head())
    
    print("\nГибридные рекомендации:")
    print(hybrid_recs[['title', 'final_score']].head())


def example_user_analysis():
    """Пример анализа пользователя"""
    print("\n=== Анализ пользователя ===")
    
    recommender = MovieRecommender()
    recommender.load_and_prepare_data()
    
    user_id = 1
    
    # Анализируем предпочтения
    recommender.analyze_user_preferences(user_id)
    
    # Получаем историю оценок пользователя
    user_ratings = recommender.data_loader.get_user_ratings(user_id)
    print(f"\nИстория оценок пользователя {user_id}:")
    print(user_ratings[['title', 'rating', 'genres']].head(10))


def example_custom_parameters():
    """Пример с настройкой параметров"""
    print("\n=== Настройка параметров ===")
    
    recommender = MovieRecommender()
    recommender.load_and_prepare_data()
    
    user_id = 1
    
    # Настраиваем collaborative filtering
    recommender.collaborative_model.train_knn_model(n_neighbors=10)
    
    # Получаем рекомендации с настройками
    collab_recs = recommender.collaborative_model.get_knn_recommendations(user_id, 5)
    print("KNN рекомендации:")
    print(collab_recs[['title', 'method']].head())
    
    # Настраиваем гибридный подход
    hybrid_recs = recommender.content_model.get_hybrid_recommendations(
        user_id, n_recommendations=5, content_weight=0.7
    )
    print("\nГибридные рекомендации (70% content-based):")
    print(hybrid_recs[['title', 'final_score']].head())


def example_batch_processing():
    """Пример пакетной обработки"""
    print("\n=== Пакетная обработка ===")
    
    recommender = MovieRecommender()
    recommender.load_and_prepare_data()
    
    # Получаем список пользователей
    user_ids = recommender.ratings_df['userId'].unique()[:5]  # Первые 5 пользователей
    
    results = {}
    
    for user_id in user_ids:
        print(f"Обрабатываем пользователя {user_id}...")
        
        # Получаем рекомендации
        collab_recs, content_recs, hybrid_recs = recommender.get_recommendations(user_id, 3)
        
        # Сохраняем результаты
        results[user_id] = {
            'collaborative': collab_recs,
            'content_based': content_recs,
            'hybrid': hybrid_recs
        }
    
    # Сохраняем все результаты
    for user_id, recs in results.items():
        recommender.save_recommendations(recs, user_id)
    
    print(f"Обработано {len(user_ids)} пользователей")


def example_data_analysis():
    """Пример анализа данных"""
    print("\n=== Анализ данных ===")
    
    recommender = MovieRecommender()
    recommender.load_and_prepare_data()
    
    # Получаем статистику
    stats = recommender.data_loader.get_movie_stats()
    
    print("Статистика данных:")
    print(f"Всего фильмов: {stats['total_movies']:,}")
    print(f"Всего оценок: {stats['total_ratings']:,}")
    print(f"Уникальных пользователей: {stats['unique_users']:,}")
    print(f"Средняя оценка: {stats['rating_stats']['mean']:.2f}")
    
    # Топ-5 жанров
    print("\nТоп-5 жанров:")
    top_genres = sorted(stats['genre_stats'].items(), key=lambda x: x[1], reverse=True)[:5]
    for genre, count in top_genres:
        print(f"{genre}: {count} фильмов")
    
    # Создаем визуализации
    recommender.create_visualizations()


def example_custom_user():
    """Пример работы с конкретным пользователем"""
    print("\n=== Работа с конкретным пользователем ===")
    
    recommender = MovieRecommender()
    recommender.load_and_prepare_data()
    
    # Выбираем пользователя с большим количеством оценок
    user_activity = recommender.ratings_df.groupby('userId').size().reset_index(name='rating_count')
    active_user = user_activity.nlargest(1, 'rating_count')['userId'].iloc[0]
    
    print(f"Выбран активный пользователь: {active_user}")
    print(f"Количество оценок: {user_activity[user_activity['userId'] == active_user]['rating_count'].iloc[0]}")
    
    # Анализируем предпочтения
    recommender.analyze_user_preferences(active_user)
    
    # Получаем рекомендации
    collab_recs, content_recs, hybrid_recs = recommender.get_recommendations(active_user, 10)
    
    # Сохраняем результаты
    recommendations = {
        'collaborative': collab_recs,
        'content_based': content_recs,
        'hybrid': hybrid_recs
    }
    recommender.save_recommendations(recommendations, active_user)
    
    print(f"Рекомендации для пользователя {active_user} сохранены")


if __name__ == "__main__":
    """Запуск всех примеров"""
    print("MovieRecommender - Примеры использования\n")
    
    try:
        # Запускаем примеры
        example_basic_usage()
        example_user_analysis()
        example_custom_parameters()
        example_batch_processing()
        example_data_analysis()
        example_custom_user()
        
        print("\n=== Все примеры выполнены успешно! ===")
        
    except Exception as e:
        print(f"Ошибка при выполнении примеров: {e}")
        import traceback
        traceback.print_exc()
