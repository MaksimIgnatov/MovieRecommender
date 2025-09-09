"""
Модуль для загрузки и обработки данных MovieLens
"""
import pandas as pd
import requests
import zipfile
import os
from typing import Tuple


class MovieLensDataLoader:
    """Класс для загрузки и обработки данных MovieLens"""
    
    def __init__(self, data_dir: str = "data"):
        self.data_dir = data_dir
        self.movies_df = None
        self.ratings_df = None
        
    def download_data(self, url: str = None) -> None:
        """Загружает данные MovieLens"""
        if url is None:
            url = ("https://files.grouplens.org/datasets/movielens/"
                   "ml-latest-small.zip")
        if not os.path.exists(self.data_dir):
            os.makedirs(self.data_dir)
            
        zip_path = os.path.join(self.data_dir, "ml-latest-small.zip")
        
        if not os.path.exists(zip_path):
            print("Загружаем данные MovieLens...")
            response = requests.get(url)
            with open(zip_path, 'wb') as f:
                f.write(response.content)
            print("Данные загружены!")
        
        # Распаковываем архив
        with zipfile.ZipFile(zip_path, 'r') as zip_ref:
            zip_ref.extractall(self.data_dir)
        print("Данные распакованы!")
    
    def load_data(self) -> Tuple[pd.DataFrame, pd.DataFrame]:
        """Загружает данные о фильмах и рейтингах"""
        movies_path = os.path.join(self.data_dir, "ml-latest-small", "movies.csv")
        ratings_path = os.path.join(self.data_dir, "ml-latest-small", "ratings.csv")
        
        if not os.path.exists(movies_path) or not os.path.exists(ratings_path):
            self.download_data()
        
        # Загружаем данные
        self.movies_df = pd.read_csv(movies_path)
        self.ratings_df = pd.read_csv(ratings_path)
        
        print(f"Загружено {len(self.movies_df)} фильмов и {len(self.ratings_df)} оценок")
        
        return self.movies_df, self.ratings_df
    
    def preprocess_data(self) -> Tuple[pd.DataFrame, pd.DataFrame]:
        """Предобработка данных"""
        if self.movies_df is None or self.ratings_df is None:
            self.load_data()
        
        # Обрабатываем жанры фильмов
        self.movies_df['genres'] = self.movies_df['genres'].str.split('|')
        
        # Создаем бинарные признаки для жанров
        all_genres = set()
        for genres_list in self.movies_df['genres']:
            all_genres.update(genres_list)
        
        for genre in all_genres:
            if genre != '(no genres listed)':
                self.movies_df[f'genre_{genre}'] = self.movies_df['genres'].apply(
                    lambda x: 1 if genre in x else 0
                )
        
        # Удаляем фильмы без жанров
        self.movies_df = self.movies_df[self.movies_df['genres'].apply(lambda x: '(no genres listed)' not in x)]
        
        print(f"После предобработки: {len(self.movies_df)} фильмов")
        
        return self.movies_df, self.ratings_df
    
    def get_user_ratings(self, user_id: int) -> pd.DataFrame:
        """Получает оценки конкретного пользователя"""
        if self.ratings_df is None:
            self.load_data()
        
        user_ratings = self.ratings_df[self.ratings_df['userId'] == user_id].copy()
        user_ratings = user_ratings.merge(self.movies_df, on='movieId', how='left')
        
        return user_ratings
    
    def get_movie_stats(self) -> dict:
        """Возвращает статистику по фильмам"""
        if self.movies_df is None or self.ratings_df is None:
            self.load_data()
        
        # Статистика по жанрам
        genre_stats = {}
        for genre in self.movies_df.columns:
            if genre.startswith('genre_'):
                genre_name = genre.replace('genre_', '')
                genre_stats[genre_name] = self.movies_df[genre].sum()
        
        # Статистика по рейтингам
        rating_stats = self.ratings_df['rating'].describe()
        
        return {
            'genre_stats': genre_stats,
            'rating_stats': rating_stats,
            'total_movies': len(self.movies_df),
            'total_ratings': len(self.ratings_df),
            'unique_users': self.ratings_df['userId'].nunique()
        }
