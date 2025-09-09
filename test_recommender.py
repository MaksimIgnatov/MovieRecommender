"""
Тесты для системы рекомендаций MovieRecommender
"""
import unittest
import pandas as pd
import numpy as np
from unittest.mock import patch, MagicMock
import sys
import os

# Добавляем текущую директорию в путь для импорта модулей
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from data_loader import MovieLensDataLoader
from collaborative_filtering import CollaborativeFiltering
from content_based_filtering import ContentBasedFiltering


class TestMovieLensDataLoader(unittest.TestCase):
    """Тесты для загрузчика данных"""
    
    def setUp(self):
        """Настройка тестовых данных"""
        self.data_loader = MovieLensDataLoader("test_data")
        
        # Создаем тестовые данные
        self.test_movies = pd.DataFrame({
            'movieId': [1, 2, 3, 4, 5],
            'title': ['Movie 1', 'Movie 2', 'Movie 3', 'Movie 4', 'Movie 5'],
            'genres': [['Action', 'Drama'], ['Comedy'], ['Action'], ['Drama', 'Romance'], ['Horror']]
        })
        
        self.test_ratings = pd.DataFrame({
            'userId': [1, 1, 2, 2, 3, 3, 4, 4],
            'movieId': [1, 2, 1, 3, 2, 4, 1, 5],
            'rating': [4.5, 3.0, 5.0, 4.0, 2.5, 3.5, 4.0, 1.0]
        })
    
    def test_preprocess_data(self):
        """Тест предобработки данных"""
        self.data_loader.movies_df = self.test_movies.copy()
        self.data_loader.ratings_df = self.test_ratings.copy()
        
        movies_processed, ratings_processed = self.data_loader.preprocess_data()
        
        # Проверяем, что созданы колонки для жанров
        genre_columns = [col for col in movies_processed.columns if col.startswith('genre_')]
        self.assertGreater(len(genre_columns), 0)
        
        # Проверяем, что жанры преобразованы в бинарные признаки
        self.assertIn('genre_Action', movies_processed.columns)
        self.assertIn('genre_Comedy', movies_processed.columns)
    
    def test_get_user_ratings(self):
        """Тест получения оценок пользователя"""
        self.data_loader.movies_df = self.test_movies.copy()
        self.data_loader.ratings_df = self.test_ratings.copy()
        
        user_ratings = self.data_loader.get_user_ratings(1)
        
        self.assertEqual(len(user_ratings), 2)  # Пользователь 1 оценил 2 фильма
        self.assertIn('title', user_ratings.columns)
        self.assertIn('genres', user_ratings.columns)


class TestCollaborativeFiltering(unittest.TestCase):
    """Тесты для collaborative filtering"""
    
    def setUp(self):
        """Настройка тестовых данных"""
        self.movies_df = pd.DataFrame({
            'movieId': [1, 2, 3, 4, 5],
            'title': ['Movie 1', 'Movie 2', 'Movie 3', 'Movie 4', 'Movie 5'],
            'genres': [['Action'], ['Comedy'], ['Action'], ['Drama'], ['Horror']]
        })
        
        self.ratings_df = pd.DataFrame({
            'userId': [1, 1, 2, 2, 3, 3, 4, 4],
            'movieId': [1, 2, 1, 3, 2, 4, 1, 5],
            'rating': [4.5, 3.0, 5.0, 4.0, 2.5, 3.5, 4.0, 1.0]
        })
        
        self.cf_model = CollaborativeFiltering(self.ratings_df, self.movies_df)
    
    def test_create_user_movie_matrix(self):
        """Тест создания матрицы пользователь-фильм"""
        matrix = self.cf_model.create_user_movie_matrix()
        
        self.assertEqual(matrix.shape[0], 4)  # 4 пользователя
        self.assertEqual(matrix.shape[1], 5)  # 5 фильмов
        self.assertIn(1, matrix.index)  # Пользователь 1 должен быть в индексе
    
    def test_find_similar_users(self):
        """Тест поиска похожих пользователей"""
        self.cf_model.create_user_movie_matrix()
        self.cf_model.calculate_user_similarity()
        
        similar_users = self.cf_model.find_similar_users(1, n_similar=2)
        
        self.assertLessEqual(len(similar_users), 2)
        self.assertIsInstance(similar_users, list)
    
    def test_get_user_recommendations(self):
        """Тест получения рекомендаций для пользователя"""
        recommendations = self.cf_model.get_user_recommendations(1, n_recommendations=3)
        
        self.assertIsInstance(recommendations, pd.DataFrame)
        self.assertLessEqual(len(recommendations), 3)


class TestContentBasedFiltering(unittest.TestCase):
    """Тесты для content-based filtering"""
    
    def setUp(self):
        """Настройка тестовых данных"""
        self.movies_df = pd.DataFrame({
            'movieId': [1, 2, 3, 4, 5],
            'title': ['Movie 1', 'Movie 2', 'Movie 3', 'Movie 4', 'Movie 5'],
            'genres': [['Action'], ['Comedy'], ['Action'], ['Drama'], ['Horror']]
        })
        
        # Добавляем колонки жанров
        for genre in ['Action', 'Comedy', 'Drama', 'Horror']:
            self.movies_df[f'genre_{genre}'] = self.movies_df['genres'].apply(
                lambda x: 1 if genre in x else 0
            )
        
        self.ratings_df = pd.DataFrame({
            'userId': [1, 1, 2, 2, 3, 3, 4, 4],
            'movieId': [1, 2, 1, 3, 2, 4, 1, 5],
            'rating': [4.5, 3.0, 5.0, 4.0, 2.5, 3.5, 4.0, 1.0]
        })
        
        self.cb_model = ContentBasedFiltering(self.movies_df, self.ratings_df)
    
    def test_prepare_movie_features(self):
        """Тест подготовки признаков фильмов"""
        features = self.cb_model.prepare_movie_features()
        
        self.assertIn('content', features.columns)
        self.assertIn('year', features.columns)
        self.assertEqual(len(features), 5)
    
    def test_get_user_preferences(self):
        """Тест получения предпочтений пользователя"""
        preferences = self.cb_model.get_user_preferences(1)
        
        self.assertIsInstance(preferences, dict)
        # Пользователь 1 оценил Action (4.5) и Comedy (3.0)
        if 'Action' in preferences:
            self.assertAlmostEqual(preferences['Action'], 4.5, places=1)
    
    def test_get_content_recommendations(self):
        """Тест получения content-based рекомендаций"""
        recommendations = self.cb_model.get_content_recommendations(1, n_recommendations=3)
        
        self.assertIsInstance(recommendations, pd.DataFrame)
        self.assertLessEqual(len(recommendations), 3)


class TestIntegration(unittest.TestCase):
    """Интеграционные тесты"""
    
    def setUp(self):
        """Настройка тестовых данных"""
        self.movies_df = pd.DataFrame({
            'movieId': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
            'title': [f'Movie {i}' for i in range(1, 11)],
            'genres': [
                ['Action', 'Drama'], ['Comedy'], ['Action'], ['Drama', 'Romance'],
                ['Horror'], ['Action', 'Comedy'], ['Drama'], ['Romance'],
                ['Action', 'Horror'], ['Comedy', 'Romance']
            ]
        })
        
        # Добавляем колонки жанров
        all_genres = ['Action', 'Comedy', 'Drama', 'Romance', 'Horror']
        for genre in all_genres:
            self.movies_df[f'genre_{genre}'] = self.movies_df['genres'].apply(
                lambda x: 1 if genre in x else 0
            )
        
        self.ratings_df = pd.DataFrame({
            'userId': [1, 1, 1, 2, 2, 2, 3, 3, 3, 4, 4, 4],
            'movieId': [1, 2, 3, 1, 4, 5, 2, 6, 7, 1, 8, 9],
            'rating': [4.5, 3.0, 5.0, 4.0, 3.5, 2.0, 4.5, 3.0, 4.0, 5.0, 4.5, 3.5]
        })
    
    def test_collaborative_content_integration(self):
        """Тест интеграции collaborative и content-based методов"""
        cf_model = CollaborativeFiltering(self.ratings_df, self.movies_df)
        cb_model = ContentBasedFiltering(self.movies_df, self.ratings_df)
        
        # Получаем рекомендации обоими методами
        cf_recs = cf_model.get_user_recommendations(1, 5)
        cb_recs = cb_model.get_content_recommendations(1, 5)
        
        # Проверяем, что оба метода возвращают результаты
        self.assertIsInstance(cf_recs, pd.DataFrame)
        self.assertIsInstance(cb_recs, pd.DataFrame)
        
        # Проверяем, что рекомендации содержат нужные колонки
        if not cf_recs.empty:
            self.assertIn('title', cf_recs.columns)
        
        if not cb_recs.empty:
            self.assertIn('title', cb_recs.columns)
    
    def test_hybrid_recommendations(self):
        """Тест гибридных рекомендаций"""
        cb_model = ContentBasedFiltering(self.movies_df, self.ratings_df)
        
        hybrid_recs = cb_model.get_hybrid_recommendations(1, 5, content_weight=0.6)
        
        self.assertIsInstance(hybrid_recs, pd.DataFrame)
        if not hybrid_recs.empty:
            self.assertIn('final_score', hybrid_recs.columns)


def run_tests():
    """Запуск всех тестов"""
    print("Запуск тестов MovieRecommender...")
    
    # Создаем test suite
    test_suite = unittest.TestSuite()
    
    # Добавляем тесты
    test_classes = [
        TestMovieLensDataLoader,
        TestCollaborativeFiltering,
        TestContentBasedFiltering,
        TestIntegration
    ]
    
    for test_class in test_classes:
        tests = unittest.TestLoader().loadTestsFromTestCase(test_class)
        test_suite.addTests(tests)
    
    # Запускаем тесты
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(test_suite)
    
    # Выводим результаты
    print(f"\nРезультаты тестирования:")
    print(f"Запущено тестов: {result.testsRun}")
    print(f"Ошибок: {len(result.errors)}")
    print(f"Неудачных: {len(result.failures)}")
    
    if result.errors:
        print("\nОшибки:")
        for test, error in result.errors:
            print(f"- {test}: {error}")
    
    if result.failures:
        print("\nНеудачные тесты:")
        for test, failure in result.failures:
            print(f"- {test}: {failure}")
    
    return result.wasSuccessful()


if __name__ == "__main__":
    success = run_tests()
    exit(0 if success else 1)
