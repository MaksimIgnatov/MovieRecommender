"""
Модуль для визуализации данных и результатов
"""
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
from typing import Dict
import os


class MovieVisualizer:
    """Класс для создания визуализаций"""
    
    def __init__(self, output_dir: str = "plots"):
        self.output_dir = output_dir
        if not os.path.exists(self.output_dir):
            os.makedirs(self.output_dir)
        
        # Настройка стиля
        plt.style.use('seaborn-v0_8')
        sns.set_palette("husl")
    
    def plot_genre_distribution(self, genre_stats: Dict[str, int], 
                              top_n: int = 15) -> None:
        """Строит график распределения жанров"""
        # Сортируем жанры по количеству фильмов
        sorted_genres = sorted(genre_stats.items(), key=lambda x: x[1], reverse=True)
        top_genres = sorted_genres[:top_n]
        
        genres, counts = zip(*top_genres)
        
        plt.figure(figsize=(12, 8))
        bars = plt.bar(range(len(genres)), counts, color='skyblue', edgecolor='navy', alpha=0.7)
        
        plt.title('Распределение фильмов по жанрам', fontsize=16, fontweight='bold')
        plt.xlabel('Жанры', fontsize=12)
        plt.ylabel('Количество фильмов', fontsize=12)
        plt.xticks(range(len(genres)), genres, rotation=45, ha='right')
        
        # Добавляем значения на столбцы
        for bar, count in zip(bars, counts):
            plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.5,
                    str(count), ha='center', va='bottom', fontweight='bold')
        
        plt.tight_layout()
        plt.savefig(os.path.join(self.output_dir, 'genre_distribution.png'), 
                   dpi=300, bbox_inches='tight')
        plt.show()
    
    def plot_rating_distribution(self, ratings_df: pd.DataFrame) -> None:
        """Строит график распределения оценок"""
        plt.figure(figsize=(12, 6))
        
        # Гистограмма оценок
        plt.subplot(1, 2, 1)
        plt.hist(ratings_df['rating'], bins=10, color='lightcoral', 
                edgecolor='darkred', alpha=0.7)
        plt.title('Распределение оценок', fontsize=14, fontweight='bold')
        plt.xlabel('Оценка', fontsize=12)
        plt.ylabel('Количество', fontsize=12)
        plt.grid(True, alpha=0.3)
        
        # Box plot оценок
        plt.subplot(1, 2, 2)
        plt.boxplot(ratings_df['rating'], patch_artist=True,
                   boxprops=dict(facecolor='lightblue', alpha=0.7))
        plt.title('Box Plot оценок', fontsize=14, fontweight='bold')
        plt.ylabel('Оценка', fontsize=12)
        plt.grid(True, alpha=0.3)
        
        plt.tight_layout()
        plt.savefig(os.path.join(self.output_dir, 'rating_distribution.png'), 
                   dpi=300, bbox_inches='tight')
        plt.show()
    
    def plot_user_activity(self, ratings_df: pd.DataFrame) -> None:
        """Строит график активности пользователей"""
        # Количество оценок на пользователя
        user_activity = ratings_df.groupby('userId').size().reset_index(name='rating_count')
        
        plt.figure(figsize=(12, 6))
        
        # Гистограмма количества оценок на пользователя
        plt.subplot(1, 2, 1)
        plt.hist(user_activity['rating_count'], bins=50, color='lightgreen', 
                edgecolor='darkgreen', alpha=0.7)
        plt.title('Распределение количества оценок на пользователя', 
                 fontsize=14, fontweight='bold')
        plt.xlabel('Количество оценок', fontsize=12)
        plt.ylabel('Количество пользователей', fontsize=12)
        plt.grid(True, alpha=0.3)
        
        # Топ-20 самых активных пользователей
        plt.subplot(1, 2, 2)
        top_users = user_activity.nlargest(20, 'rating_count')
        plt.barh(range(len(top_users)), top_users['rating_count'], 
                color='orange', alpha=0.7)
        plt.title('Топ-20 самых активных пользователей', 
                 fontsize=14, fontweight='bold')
        plt.xlabel('Количество оценок', fontsize=12)
        plt.ylabel('Пользователи', fontsize=12)
        plt.yticks(range(len(top_users)), [f"User {uid}" for uid in top_users['userId']])
        plt.grid(True, alpha=0.3)
        
        plt.tight_layout()
        plt.savefig(os.path.join(self.output_dir, 'user_activity.png'), 
                   dpi=300, bbox_inches='tight')
        plt.show()
    
    def plot_movie_popularity(self, ratings_df: pd.DataFrame, movies_df: pd.DataFrame, 
                            top_n: int = 20) -> None:
        """Строит график популярности фильмов"""
        # Количество оценок на фильм
        movie_popularity = ratings_df.groupby('movieId').agg({
            'rating': ['count', 'mean']
        }).round(2)
        
        movie_popularity.columns = ['rating_count', 'avg_rating']
        movie_popularity = movie_popularity.reset_index()
        
        # Объединяем с данными о фильмах
        movie_popularity = movie_popularity.merge(movies_df[['movieId', 'title']], on='movieId')
        
        # Топ фильмов по количеству оценок
        top_movies = movie_popularity.nlargest(top_n, 'rating_count')
        
        plt.figure(figsize=(14, 8))
        bars = plt.barh(range(len(top_movies)), top_movies['rating_count'], 
                       color='purple', alpha=0.7)
        
        plt.title(f'Топ-{top_n} самых популярных фильмов', fontsize=16, fontweight='bold')
        plt.xlabel('Количество оценок', fontsize=12)
        plt.ylabel('Фильмы', fontsize=12)
        
        # Обрезаем длинные названия
        movie_titles = [title[:50] + '...' if len(title) > 50 else title 
                       for title in top_movies['title']]
        plt.yticks(range(len(top_movies)), movie_titles)
        
        # Добавляем значения на столбцы
        for i, (bar, count) in enumerate(zip(bars, top_movies['rating_count'])):
            plt.text(bar.get_width() + 0.5, bar.get_y() + bar.get_height()/2,
                    str(count), ha='left', va='center', fontweight='bold')
        
        plt.tight_layout()
        plt.savefig(os.path.join(self.output_dir, 'movie_popularity.png'), 
                   dpi=300, bbox_inches='tight')
        plt.show()
    
    def plot_recommendation_comparison(self, collaborative_recs: pd.DataFrame, 
                                     content_recs: pd.DataFrame) -> None:
        """Сравнивает рекомендации от разных методов"""
        if collaborative_recs.empty or content_recs.empty:
            print("Недостаточно данных для сравнения рекомендаций")
            return
        
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 8))
        
        # Collaborative filtering рекомендации
        ax1.barh(range(len(collaborative_recs)), 
                collaborative_recs.get('predicted_rating', [1] * len(collaborative_recs)),
                color='blue', alpha=0.7)
        ax1.set_title('Collaborative Filtering', fontsize=14, fontweight='bold')
        ax1.set_xlabel('Предсказанная оценка', fontsize=12)
        ax1.set_ylabel('Фильмы', fontsize=12)
        
        # Обрезаем длинные названия
        collab_titles = [title[:30] + '...' if len(title) > 30 else title 
                        for title in collaborative_recs['title']]
        ax1.set_yticks(range(len(collaborative_recs)))
        ax1.set_yticklabels(collab_titles)
        
        # Content-based рекомендации
        ax2.barh(range(len(content_recs)), 
                content_recs.get('score', [1] * len(content_recs)),
                color='red', alpha=0.7)
        ax2.set_title('Content-Based Filtering', fontsize=14, fontweight='bold')
        ax2.set_xlabel('Оценка сходства', fontsize=12)
        ax2.set_ylabel('Фильмы', fontsize=12)
        
        # Обрезаем длинные названия
        content_titles = [title[:30] + '...' if len(title) > 30 else title 
                         for title in content_recs['title']]
        ax2.set_yticks(range(len(content_recs)))
        ax2.set_yticklabels(content_titles)
        
        plt.tight_layout()
        plt.savefig(os.path.join(self.output_dir, 'recommendation_comparison.png'), 
                   dpi=300, bbox_inches='tight')
        plt.show()
    
    def plot_user_preferences(self, user_preferences: Dict[str, float]) -> None:
        """Строит график предпочтений пользователя по жанрам"""
        if not user_preferences:
            print("Нет данных о предпочтениях пользователя")
            return
        
        # Сортируем жанры по оценке
        sorted_preferences = sorted(user_preferences.items(), key=lambda x: x[1], reverse=True)
        genres, ratings = zip(*sorted_preferences)
        
        plt.figure(figsize=(12, 8))
        bars = plt.bar(range(len(genres)), ratings, color='gold', 
                      edgecolor='orange', alpha=0.7)
        
        plt.title('Предпочтения пользователя по жанрам', fontsize=16, fontweight='bold')
        plt.xlabel('Жанры', fontsize=12)
        plt.ylabel('Средняя оценка', fontsize=12)
        plt.xticks(range(len(genres)), genres, rotation=45, ha='right')
        
        # Добавляем значения на столбцы
        for bar, rating in zip(bars, ratings):
            plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.01,
                    f'{rating:.2f}', ha='center', va='bottom', fontweight='bold')
        
        plt.tight_layout()
        plt.savefig(os.path.join(self.output_dir, 'user_preferences.png'), 
                   dpi=300, bbox_inches='tight')
        plt.show()
    
    def create_summary_plot(self, stats: Dict) -> None:
        """Создает сводный график с основной статистикой"""
        fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(16, 12))
        
        # Общая статистика
        stats_text = f"""
        Общая статистика:
        • Всего фильмов: {stats['total_movies']:,}
        • Всего оценок: {stats['total_ratings']:,}
        • Уникальных пользователей: {stats['unique_users']:,}
        • Средняя оценка: {stats['rating_stats']['mean']:.2f}
        """
        
        ax1.text(0.1, 0.5, stats_text, transform=ax1.transAxes, fontsize=12,
                verticalalignment='center', bbox=dict(boxstyle="round,pad=0.3", 
                facecolor="lightblue", alpha=0.7))
        ax1.set_title('Общая статистика', fontsize=14, fontweight='bold')
        ax1.axis('off')
        
        # Топ-10 жанров
        genre_stats = stats['genre_stats']
        top_genres = sorted(genre_stats.items(), key=lambda x: x[1], reverse=True)[:10]
        genres, counts = zip(*top_genres)
        
        ax2.bar(range(len(genres)), counts, color='lightcoral', alpha=0.7)
        ax2.set_title('Топ-10 жанров', fontsize=14, fontweight='bold')
        ax2.set_xlabel('Жанры', fontsize=10)
        ax2.set_ylabel('Количество фильмов', fontsize=10)
        ax2.set_xticks(range(len(genres)))
        ax2.set_xticklabels(genres, rotation=45, ha='right')
        
        # Распределение оценок (упрощенное)
        rating_dist = stats['rating_stats']
        ax3.bar(['Min', '25%', 'Median', '75%', 'Max'], 
               [rating_dist['min'], rating_dist['25%'], rating_dist['50%'], 
                rating_dist['75%'], rating_dist['max']], 
               color='lightgreen', alpha=0.7)
        ax3.set_title('Распределение оценок', fontsize=14, fontweight='bold')
        ax3.set_ylabel('Оценка', fontsize=10)
        
        # Информация о системе
        info_text = """
        Система рекомендаций MovieRecommender:
        
        Методы:
        • Collaborative Filtering
        • Content-Based Filtering
        • Гибридный подход
        
        Возможности:
        • Анализ предпочтений
        • Визуализация данных
        • Экспорт результатов
        """
        
        ax4.text(0.1, 0.5, info_text, transform=ax4.transAxes, fontsize=11,
                verticalalignment='center', bbox=dict(boxstyle="round,pad=0.3", 
                facecolor="lightyellow", alpha=0.7))
        ax4.set_title('О системе', fontsize=14, fontweight='bold')
        ax4.axis('off')
        
        plt.tight_layout()
        plt.savefig(os.path.join(self.output_dir, 'summary_plot.png'), 
                   dpi=300, bbox_inches='tight')
        plt.show()
