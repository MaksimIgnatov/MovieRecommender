"""
Основной файл для запуска системы рекомендаций MovieRecommender
"""
from data_loader import MovieLensDataLoader
from collaborative_filtering import CollaborativeFiltering
from content_based_filtering import ContentBasedFiltering
from visualization import MovieVisualizer
from config import get_config, validate_config
import os


class MovieRecommender:
    """Главный класс системы рекомендаций"""
    
    def __init__(self, config=None, scenario='demo'):
        self.config = config or get_config(scenario)
        validate_config(self.config)
        
        self.data_loader = MovieLensDataLoader(self.config['data']['data_dir'])
        self.movies_df = None
        self.ratings_df = None
        self.collaborative_model = None
        self.content_model = None
        self.visualizer = MovieVisualizer(self.config['visualization']['output_dir'])
        
    def load_and_prepare_data(self):
        """Загружает и подготавливает данные"""
        print("=== Загрузка и подготовка данных ===")
        self.movies_df, self.ratings_df = self.data_loader.load_data()
        self.movies_df, self.ratings_df = self.data_loader.preprocess_data()
        
        # Инициализируем модели
        self.collaborative_model = CollaborativeFiltering(self.ratings_df, self.movies_df)
        self.content_model = ContentBasedFiltering(self.movies_df, self.ratings_df)
        
        print("Данные загружены и подготовлены!")
    
    def get_recommendations(self, user_id: int, n_recommendations: int = 10):
        """Получает рекомендации для пользователя"""
        print(f"\n=== Рекомендации для пользователя {user_id} ===")
        
        # Проверяем, есть ли пользователь в данных
        if user_id not in self.ratings_df['userId'].values:
            print(f"Пользователь {user_id} не найден в данных")
            return None, None, None
        
        # Получаем информацию о пользователе
        user_ratings = self.data_loader.get_user_ratings(user_id)
        print(f"Пользователь оценил {len(user_ratings)} фильмов")
        print(f"Средняя оценка: {user_ratings['rating'].mean():.2f}")
        
        # Collaborative filtering рекомендации
        print("\n--- Collaborative Filtering ---")
        collab_recs = self.collaborative_model.get_user_recommendations(user_id, n_recommendations)
        
        # Content-based рекомендации
        print("--- Content-Based Filtering ---")
        content_recs = self.content_model.get_content_recommendations(user_id, n_recommendations)
        
        # Гибридные рекомендации
        print("--- Гибридные рекомендации ---")
        hybrid_recs = self.content_model.get_hybrid_recommendations(user_id, n_recommendations)
        
        return collab_recs, content_recs, hybrid_recs
    
    def save_recommendations(self, recommendations: dict, user_id: int):
        """Сохраняет рекомендации в CSV файлы"""
        output_dir = "results"
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)
        
        for method, recs_df in recommendations.items():
            if not recs_df.empty:
                filename = f"{output_dir}/user_{user_id}_{method}_recommendations.csv"
                recs_df.to_csv(filename, index=False, encoding='utf-8')
                print(f"Рекомендации {method} сохранены в {filename}")
    
    def create_visualizations(self):
        """Создает визуализации данных"""
        print("\n=== Создание визуализаций ===")
        
        # Получаем статистику
        stats = self.data_loader.get_movie_stats()
        
        # Создаем визуализации
        self.visualizer.plot_genre_distribution(stats['genre_stats'])
        self.visualizer.plot_rating_distribution(self.ratings_df)
        self.visualizer.plot_user_activity(self.ratings_df)
        self.visualizer.plot_movie_popularity(self.ratings_df, self.movies_df)
        self.visualizer.create_summary_plot(stats)
        
        print("Визуализации сохранены в папку plots/")
    
    def analyze_user_preferences(self, user_id: int):
        """Анализирует предпочтения пользователя"""
        print(f"\n=== Анализ предпочтений пользователя {user_id} ===")
        
        if user_id not in self.ratings_df['userId'].values:
            print(f"Пользователь {user_id} не найден в данных")
            return
        
        # Получаем предпочтения по жанрам
        user_preferences = self.content_model.get_user_preferences(user_id)
        
        if user_preferences:
            print("Предпочтения по жанрам:")
            for genre, rating in sorted(user_preferences.items(), key=lambda x: x[1], reverse=True):
                print(f"  {genre}: {rating:.2f}")
            
            # Создаем визуализацию предпочтений
            self.visualizer.plot_user_preferences(user_preferences)
        else:
            print("Недостаточно данных для анализа предпочтений")
    
    def run_demo(self):
        """Запускает демонстрацию системы"""
        print("=== MovieRecommender - Система рекомендаций фильмов ===\n")
        
        # Загружаем данные
        self.load_and_prepare_data()
        
        # Создаем визуализации
        self.create_visualizations()
        
        # Получаем список доступных пользователей
        available_users = self.ratings_df['userId'].unique()
        print(f"\nДоступно пользователей: {len(available_users)}")
        print(f"ID пользователей: {sorted(available_users)[:10]}...")
        
        # Демонстрация для нескольких пользователей
        demo_users = [1, 2, 3] if all(uid in available_users for uid in [1, 2, 3]) else available_users[:3]
        
        for user_id in demo_users:
            print(f"\n{'='*50}")
            print(f"ДЕМОНСТРАЦИЯ ДЛЯ ПОЛЬЗОВАТЕЛЯ {user_id}")
            print(f"{'='*50}")
            
            # Анализируем предпочтения
            self.analyze_user_preferences(user_id)
            
            # Получаем рекомендации
            collab_recs, content_recs, hybrid_recs = self.get_recommendations(user_id, 10)
            
            if collab_recs is not None:
                # Сохраняем рекомендации
                recommendations = {
                    'collaborative': collab_recs,
                    'content_based': content_recs,
                    'hybrid': hybrid_recs
                }
                self.save_recommendations(recommendations, user_id)
                
                # Выводим результаты
                print(f"\n--- Топ-10 рекомендаций (Collaborative) ---")
                for i, (_, movie) in enumerate(collab_recs.head(5).iterrows(), 1):
                    print(f"{i}. {movie['title']} (Предсказанная оценка: {movie.get('predicted_rating', 'N/A'):.2f})")
                
                print(f"\n--- Топ-10 рекомендаций (Content-Based) ---")
                for i, (_, movie) in enumerate(content_recs.head(5).iterrows(), 1):
                    print(f"{i}. {movie['title']} (Оценка сходства: {movie.get('score', 'N/A'):.2f})")
                
                print(f"\n--- Топ-10 рекомендаций (Гибридные) ---")
                for i, (_, movie) in enumerate(hybrid_recs.head(5).iterrows(), 1):
                    print(f"{i}. {movie['title']} (Финальная оценка: {movie.get('final_score', 'N/A'):.2f})")
        
        print(f"\n{'='*50}")
        print("ДЕМОНСТРАЦИЯ ЗАВЕРШЕНА")
        print("Результаты сохранены в папку results/")
        print("Графики сохранены в папку plots/")
        print(f"{'='*50}")


def main():
    """Главная функция"""
    try:
        # Получаем конфигурацию
        config = get_config('demo')
        
        # Создаем и запускаем систему рекомендаций
        recommender = MovieRecommender(config=config, scenario='demo')
        recommender.run_demo()
        
    except Exception as e:
        print(f"Ошибка при выполнении: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
