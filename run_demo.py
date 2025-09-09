#!/usr/bin/env python3
"""
Простой скрипт для запуска демонстрации MovieRecommender
"""
import sys
import os

# Добавляем текущую директорию в путь
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from main import main

if __name__ == "__main__":
    print("🎬 Запуск MovieRecommender - Система рекомендаций фильмов")
    print("=" * 60)
    
    try:
        main()
        print("\n✅ Демонстрация завершена успешно!")
    except KeyboardInterrupt:
        print("\n⏹️  Демонстрация прервана пользователем")
    except Exception as e:
        print(f"\n❌ Ошибка при выполнении: {e}")
        sys.exit(1)
