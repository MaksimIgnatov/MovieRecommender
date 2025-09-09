"""
Модуль для content-based filtering рекомендаций
"""
import pandas as pd
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.feature_extraction.text import TfidfVectorizer
from typing import List, Tuple


class ContentBasedFiltering:
    """Класс для content-based filtering рекомендаций"""
    
    def __init__(self, movies_df: pd.DataFrame, ratings_df: pd.DataFrame):
        self.movies_df = movies_df
        self.ratings_df = ratings_df
        self.movie_features = None
        self.movie_similarity = None
        self.tfidf_matrix = None
        self.tfidf_vectorizer = None
        
    def prepare_movie_features(self) -> pd.DataFrame:
        """Подготавливает признаки фильмов для content-based рекомендаций"""
        # Создаем копию данных о фильмах
        movie_features = self.movies_df.copy()
        
        # Создаем текстовое описание фильма из жанров
        movie_features['content'] = movie_features['genres'].apply(
            lambda x: ' '.join(x) if isinstance(x, list) else str(x)
        )
        
        # Добавляем год выпуска из названия (если есть)
        movie_features['year'] = movie_features['title'].str.extract(r'\((\d{4})\)')
        movie_features['year'] = pd.to_numeric(movie_features['year'], errors='coerce')
        
        # Заполняем пропущенные годы
        movie_features['year'] = movie_features['year'].fillna(movie_features['year'].median())
        
        # Создаем признаки по жанрам
        genre_columns = [col for col in movie_features.columns if col.startswith('genre_')]
        self.movie_features = movie_features[['movieId', 'title', 'genres', 'content', 'year'] + genre_columns]
        
        print(f"Подготовлены признаки для {len(self.movie_features)} фильмов")
        return self.movie_features
    
    def create_tfidf_matrix(self) -> np.ndarray:
        """Создает TF-IDF матрицу для жанров фильмов"""
        if self.movie_features is None:
            self.prepare_movie_features()
        
        # Создаем TF-IDF векторizer
        self.tfidf_vectorizer = TfidfVectorizer(
            stop_words='english',
            ngram_range=(1, 2),
            max_features=1000
        )
        
        # Применяем TF-IDF к жанрам
        self.tfidf_matrix = self.tfidf_vectorizer.fit_transform(
            self.movie_features['content'].fillna('')
        )
        
        print(f"Создана TF-IDF матрица: {self.tfidf_matrix.shape}")
        return self.tfidf_matrix
    
    def calculate_movie_similarity(self) -> np.ndarray:
        """Вычисляет сходство между фильмами"""
        if self.tfidf_matrix is None:
            self.create_tfidf_matrix()
        
        # Вычисляем косинусное сходство
        self.movie_similarity = cosine_similarity(self.tfidf_matrix)
        
        print("Вычислено сходство между фильмами")
        return self.movie_similarity
    
    def find_similar_movies(self, movie_id: int, n_similar: int = 5) -> List[Tuple[int, float]]:
        """Находит похожие фильмы"""
        if self.movie_similarity is None:
            self.calculate_movie_similarity()
        
        if movie_id not in self.movie_features['movieId'].values:
            return []
        
        movie_idx = self.movie_features[self.movie_features['movieId'] == movie_id].index[0]
        movie_similarities = self.movie_similarity[movie_idx]
        
        # Получаем индексы похожих фильмов (исключая сам фильм)
        similar_movie_indices = np.argsort(movie_similarities)[::-1][1:n_similar+1]
        
        similar_movies = []
        for idx in similar_movie_indices:
            similar_movie_id = self.movie_features.iloc[idx]['movieId']
            similarity_score = movie_similarities[idx]
            similar_movies.append((similar_movie_id, similarity_score))
        
        return similar_movies
    
    def get_user_preferences(self, user_id: int) -> dict:
        """Анализирует предпочтения пользователя по жанрам"""
        user_ratings = self.ratings_df[self.ratings_df['userId'] == user_id]
        
        if len(user_ratings) == 0:
            return {}
        
        # Объединяем с данными о фильмах
        user_movies = user_ratings.merge(self.movies_df, on='movieId', how='left')
        
        # Вычисляем средние оценки по жанрам
        genre_preferences = {}
        genre_columns = [col for col in self.movies_df.columns if col.startswith('genre_')]
        
        for genre_col in genre_columns:
            genre_name = genre_col.replace('genre_', '')
            genre_movies = user_movies[user_movies[genre_col] == 1]
            
            if len(genre_movies) > 0:
                avg_rating = genre_movies['rating'].mean()
                genre_preferences[genre_name] = avg_rating
        
        return genre_preferences
    
    def get_content_recommendations(self, user_id: int, n_recommendations: int = 10) -> pd.DataFrame:
        """Получает content-based рекомендации для пользователя"""
        if self.movie_features is None:
            self.prepare_movie_features()
        
        # Получаем предпочтения пользователя
        user_preferences = self.get_user_preferences(user_id)
        
        if not user_preferences:
            print(f"Недостаточно данных о предпочтениях пользователя {user_id}")
            return pd.DataFrame()
        
        # Получаем фильмы, которые уже оценил пользователь
        user_movies = set(self.ratings_df[self.ratings_df['userId'] == user_id]['movieId'])
        
        # Вычисляем рейтинг для каждого фильма на основе жанров
        movie_scores = []
        
        for _, movie in self.movie_features.iterrows():
            if movie['movieId'] in user_movies:
                continue  # Пропускаем уже оцененные фильмы
            
            score = 0
            total_weight = 0
            
            # Вычисляем взвешенную оценку на основе жанров
            for genre_col in self.movie_features.columns:
                if genre_col.startswith('genre_'):
                    genre_name = genre_col.replace('genre_', '')
                    if genre_name in user_preferences and movie[genre_col] == 1:
                        score += user_preferences[genre_name]
                        total_weight += 1
            
            if total_weight > 0:
                movie_scores.append({
                    'movieId': movie['movieId'],
                    'title': movie['title'],
                    'genres': movie['genres'],
                    'score': score / total_weight
                })
        
        # Сортируем по убыванию оценки
        movie_scores.sort(key=lambda x: x['score'], reverse=True)
        
        # Создаем DataFrame с рекомендациями
        recommended_movies = movie_scores[:n_recommendations]
        
        return pd.DataFrame(recommended_movies)
    
    def get_hybrid_recommendations(self, user_id: int, n_recommendations: int = 10, 
                                 content_weight: float = 0.6) -> pd.DataFrame:
        """Получает гибридные рекомендации (content-based + collaborative)"""
        # Получаем content-based рекомендации
        content_recs = self.get_content_recommendations(user_id, n_recommendations * 2)
        
        if content_recs.empty:
            return pd.DataFrame()
        
        # Добавляем collaborative компонент
        user_ratings = self.ratings_df[self.ratings_df['userId'] == user_id]
        avg_user_rating = user_ratings['rating'].mean() if len(user_ratings) > 0 else 3.0
        
        # Вычисляем финальные оценки
        content_recs['final_score'] = (
            content_recs['score'] * content_weight + 
            avg_user_rating * (1 - content_weight)
        )
        
        # Сортируем по финальной оценке
        content_recs = content_recs.sort_values('final_score', ascending=False)
        
        return content_recs.head(n_recommendations)
