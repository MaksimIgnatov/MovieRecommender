"""
Модуль для collaborative filtering рекомендаций
"""
import pandas as pd
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.neighbors import NearestNeighbors
from typing import List, Tuple


class CollaborativeFiltering:
    """Класс для collaborative filtering рекомендаций"""
    
    def __init__(self, ratings_df: pd.DataFrame, movies_df: pd.DataFrame):
        self.ratings_df = ratings_df
        self.movies_df = movies_df
        self.user_movie_matrix = None
        self.user_similarity = None
        self.model = None
        
    def create_user_movie_matrix(self) -> pd.DataFrame:
        """Создает матрицу пользователь-фильм"""
        # Создаем pivot table с рейтингами
        self.user_movie_matrix = self.ratings_df.pivot_table(
            index='userId', 
            columns='movieId', 
            values='rating'
        ).fillna(0)
        
        print(f"Создана матрица пользователь-фильм: {self.user_movie_matrix.shape}")
        return self.user_movie_matrix
    
    def calculate_user_similarity(self) -> np.ndarray:
        """Вычисляет косинусное сходство между пользователями"""
        if self.user_movie_matrix is None:
            self.create_user_movie_matrix()
        
        # Вычисляем косинусное сходство
        self.user_similarity = cosine_similarity(self.user_movie_matrix)
        
        print("Вычислено сходство между пользователями")
        return self.user_similarity
    
    def find_similar_users(self, user_id: int, n_similar: int = 5) -> List[Tuple[int, float]]:
        """Находит похожих пользователей"""
        if self.user_similarity is None:
            self.calculate_user_similarity()
        
        if user_id not in self.user_movie_matrix.index:
            return []
        
        user_idx = self.user_movie_matrix.index.get_loc(user_id)
        user_similarities = self.user_similarity[user_idx]
        
        # Получаем индексы похожих пользователей (исключая самого пользователя)
        similar_user_indices = np.argsort(user_similarities)[::-1][1:n_similar+1]
        
        similar_users = []
        for idx in similar_user_indices:
            similar_user_id = self.user_movie_matrix.index[idx]
            similarity_score = user_similarities[idx]
            similar_users.append((similar_user_id, similarity_score))
        
        return similar_users
    
    def get_user_recommendations(self, user_id: int, n_recommendations: int = 10) -> pd.DataFrame:
        """Получает рекомендации для пользователя"""
        if self.user_movie_matrix is None:
            self.create_user_movie_matrix()
        
        if user_id not in self.user_movie_matrix.index:
            print(f"Пользователь {user_id} не найден в данных")
            return pd.DataFrame()
        
        # Находим похожих пользователей
        similar_users = self.find_similar_users(user_id, n_similar=10)
        
        if not similar_users:
            return pd.DataFrame()
        
        # Получаем фильмы, которые оценили похожие пользователи
        user_movies = set(self.ratings_df[self.ratings_df['userId'] == user_id]['movieId'])
        
        # Собираем рекомендации от похожих пользователей
        recommendations = {}
        
        for similar_user_id, similarity_score in similar_users:
            similar_user_ratings = self.ratings_df[
                (self.ratings_df['userId'] == similar_user_id) & 
                (self.ratings_df['movieId'].isin(self.movies_df['movieId']))
            ]
            
            for _, rating_row in similar_user_ratings.iterrows():
                movie_id = rating_row['movieId']
                rating = rating_row['rating']
                
                if movie_id not in user_movies:  # Фильм не оценен пользователем
                    if movie_id not in recommendations:
                        recommendations[movie_id] = []
                    recommendations[movie_id].append(rating * similarity_score)
        
        # Вычисляем средневзвешенные оценки
        movie_scores = {}
        for movie_id, scores in recommendations.items():
            movie_scores[movie_id] = np.mean(scores)
        
        # Сортируем по убыванию оценки
        sorted_movies = sorted(movie_scores.items(), key=lambda x: x[1], reverse=True)
        
        # Создаем DataFrame с рекомендациями
        recommended_movies = []
        for movie_id, score in sorted_movies[:n_recommendations]:
            movie_info = self.movies_df[self.movies_df['movieId'] == movie_id].iloc[0]
            recommended_movies.append({
                'movieId': movie_id,
                'title': movie_info['title'],
                'genres': movie_info['genres'],
                'predicted_rating': score
            })
        
        return pd.DataFrame(recommended_movies)
    
    def train_knn_model(self, n_neighbors: int = 5) -> None:
        """Обучает модель KNN для рекомендаций"""
        if self.user_movie_matrix is None:
            self.create_user_movie_matrix()
        
        self.model = NearestNeighbors(
            n_neighbors=n_neighbors, 
            metric='cosine', 
            algorithm='brute'
        )
        self.model.fit(self.user_movie_matrix)
        
        print(f"Модель KNN обучена с {n_neighbors} соседями")
    
    def get_knn_recommendations(self, user_id: int, n_recommendations: int = 10) -> pd.DataFrame:
        """Получает рекомендации с помощью KNN"""
        if self.model is None:
            self.train_knn_model()
        
        if user_id not in self.user_movie_matrix.index:
            print(f"Пользователь {user_id} не найден в данных")
            return pd.DataFrame()
        
        user_idx = self.user_movie_matrix.index.get_loc(user_id)
        user_vector = self.user_movie_matrix.iloc[user_idx].values.reshape(1, -1)
        
        # Находим ближайших соседей
        distances, indices = self.model.kneighbors(user_vector)
        
        # Получаем фильмы, которые оценили соседи, но не оценил пользователь
        user_movies = set(self.ratings_df[self.ratings_df['userId'] == user_id]['movieId'])
        
        neighbor_movies = set()
        for neighbor_idx in indices[0][1:]:  # Исключаем самого пользователя
            neighbor_id = self.user_movie_matrix.index[neighbor_idx]
            neighbor_movie_ids = self.ratings_df[self.ratings_df['userId'] == neighbor_id]['movieId']
            neighbor_movies.update(neighbor_movie_ids)
        
        # Рекомендуем фильмы, которые не оценил пользователь
        recommended_movie_ids = neighbor_movies - user_movies
        
        # Создаем DataFrame с рекомендациями
        recommended_movies = []
        for movie_id in list(recommended_movie_ids)[:n_recommendations]:
            movie_info = self.movies_df[self.movies_df['movieId'] == movie_id].iloc[0]
            recommended_movies.append({
                'movieId': movie_id,
                'title': movie_info['title'],
                'genres': movie_info['genres'],
                'method': 'KNN'
            })
        
        return pd.DataFrame(recommended_movies)
