#!/usr/bin/env python3
"""
Скрипты для работы с Docker контейнерами MovieRecommender
"""
import subprocess
import sys
import os


def run_command(command, description):
    """Выполняет команду и выводит результат"""
    print(f"🔄 {description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, 
                              capture_output=True, text=True)
        print(f"✅ {description} выполнено успешно!")
        if result.stdout:
            print(result.stdout)
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Ошибка при {description.lower()}:")
        print(f"Код ошибки: {e.returncode}")
        if e.stdout:
            print(f"Вывод: {e.stdout}")
        if e.stderr:
            print(f"Ошибка: {e.stderr}")
        return False


def build_image():
    """Собирает Docker образ"""
    command = "docker build -t movie-recommender ."
    return run_command(command, "Сборка Docker образа")


def run_container():
    """Запускает контейнер с демонстрацией"""
    command = "docker run --rm -v $(pwd)/data:/app/data -v $(pwd)/plots:/app/plots -v $(pwd)/results:/app/results movie-recommender"
    return run_command(command, "Запуск контейнера")


def run_with_compose():
    """Запускает с помощью docker-compose"""
    command = "docker-compose up --build movie-recommender"
    return run_command(command, "Запуск с docker-compose")


def run_jupyter():
    """Запускает Jupyter notebook"""
    command = "docker-compose up jupyter"
    return run_command(command, "Запуск Jupyter notebook")


def run_tests():
    """Запускает тесты в контейнере"""
    command = "docker-compose up test"
    return run_command(command, "Запуск тестов")


def clean_containers():
    """Очищает контейнеры и образы"""
    commands = [
        "docker-compose down",
        "docker system prune -f",
        "docker image rm movie-recommender 2>/dev/null || true"
    ]
    
    for cmd in commands:
        run_command(cmd, f"Выполнение: {cmd}")


def show_help():
    """Показывает справку"""
    help_text = """
🐳 Docker скрипты для MovieRecommender

Доступные команды:
  build      - Собрать Docker образ
  run        - Запустить контейнер с демонстрацией
  compose    - Запустить с docker-compose
  jupyter    - Запустить Jupyter notebook
  test       - Запустить тесты
  clean      - Очистить контейнеры и образы
  help       - Показать эту справку

Примеры использования:
  python docker_scripts.py build
  python docker_scripts.py run
  python docker_scripts.py compose
  python docker_scripts.py jupyter
  python docker_scripts.py test
  python docker_scripts.py clean
"""
    print(help_text)


def main():
    """Главная функция"""
    if len(sys.argv) < 2:
        show_help()
        return
    
    command = sys.argv[1].lower()
    
    if command == "build":
        build_image()
    elif command == "run":
        run_container()
    elif command == "compose":
        run_with_compose()
    elif command == "jupyter":
        run_jupyter()
    elif command == "test":
        run_tests()
    elif command == "clean":
        clean_containers()
    elif command == "help":
        show_help()
    else:
        print(f"❌ Неизвестная команда: {command}")
        show_help()


if __name__ == "__main__":
    main()
