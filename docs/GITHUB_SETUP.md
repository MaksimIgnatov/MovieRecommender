# 🚀 Настройка GitHub репозитория

## Создание репозитория на GitHub

1. **Перейдите на GitHub.com** и войдите в свой аккаунт

2. **Создайте новый репозиторий:**
   - Нажмите кнопку "New" или "+" в правом верхнем углу
   - Выберите "New repository"
   - Название: `MovieRecommender`
   - Описание: `🎬 Рекомендательная система фильмов на основе машинного обучения`
   - Выберите "Public" (или "Private" если хотите)
   - **НЕ** инициализируйте с README, .gitignore или лицензией (у нас уже есть)
   - Нажмите "Create repository"

3. **Скопируйте URL репозитория** (будет что-то вроде `https://github.com/yourusername/MovieRecommender.git`)

## Подключение локального репозитория к GitHub

Выполните следующие команды в терминале:

```bash
# Добавьте удаленный репозиторий (замените URL на свой)
git remote add origin https://github.com/yourusername/MovieRecommender.git

# Переименуйте ветку в main (современный стандарт)
git branch -M main

# Загрузите код на GitHub
git push -u origin main
```

## Настройка репозитория

### 1. Добавьте описание и темы
- Перейдите в Settings → General
- Добавьте описание: `🎬 Рекомендательная система фильмов на основе машинного обучения`
- Добавьте темы: `machine-learning`, `recommendation-system`, `python`, `docker`, `collaborative-filtering`, `content-based-filtering`

### 2. Настройте About секцию
- Перейдите в Settings → General → About
- Добавьте веб-сайт (если есть)
- Добавьте URL репозитория

### 3. Включите Issues и Wiki
- Перейдите в Settings → Features
- Включите Issues
- Включите Wiki (опционально)
- Включите Discussions (опционально)

### 4. Настройте ветки
- Перейдите в Settings → Branches
- Установите `main` как default branch
- Добавьте правила защиты для main ветки (опционально)

## Создание красивого README

### 1. Обновите README.md
Замените содержимое `docs/README.md` на `docs/COVER.md` для красивого отображения:

```bash
cp docs/COVER.md README.md
```

### 2. Добавьте скриншоты
Создайте папку `screenshots/` и добавьте:
- `screenshots/demo.png` - скриншот работы системы
- `screenshots/plots.png` - примеры графиков
- `screenshots/docker.png` - работа с Docker

### 3. Настройте GitHub Pages (опционально)
- Перейдите в Settings → Pages
- Выберите source: "Deploy from a branch"
- Выберите branch: "main"
- Выберите folder: "/ (root)"
- Нажмите "Save"

## Настройка Actions (CI/CD)

### 1. Создайте файл `.github/workflows/ci.yml`:

```yaml
name: CI/CD Pipeline

on:
  push:
    branches: [ main, develop ]
  pull_request:
    branches: [ main ]

jobs:
  test:
    runs-on: ubuntu-latest
    
    steps:
    - uses: actions/checkout@v3
    
    - name: Set up Python
      uses: actions/setup-python@v4
      with:
        python-version: '3.12'
    
    - name: Install dependencies
      run: |
        python -m pip install --upgrade pip
        pip install -r requirements.txt
    
    - name: Run tests
      run: |
        python test_recommender.py
    
    - name: Run linting
      run: |
        pip install flake8
        flake8 . --count --select=E9,F63,F7,F82 --show-source --statistics

  docker:
    runs-on: ubuntu-latest
    
    steps:
    - uses: actions/checkout@v3
    
    - name: Build Docker image
      run: |
        docker build -t movie-recommender .
    
    - name: Test Docker container
      run: |
        docker run --rm movie-recommender python test_recommender.py
```

### 2. Создайте файл `.github/workflows/docker.yml`:

```yaml
name: Docker Build and Push

on:
  push:
    branches: [ main ]
    tags: [ 'v*' ]

jobs:
  build:
    runs-on: ubuntu-latest
    
    steps:
    - uses: actions/checkout@v3
    
    - name: Set up Docker Buildx
      uses: docker/setup-buildx-action@v2
    
    - name: Login to Docker Hub
      uses: docker/login-action@v2
      with:
        username: ${{ secrets.DOCKER_USERNAME }}
        password: ${{ secrets.DOCKER_PASSWORD }}
    
    - name: Build and push
      uses: docker/build-push-action@v3
      with:
        context: .
        push: true
        tags: |
          yourusername/movie-recommender:latest
          yourusername/movie-recommender:${{ github.sha }}
```

## Настройка секретов

1. Перейдите в Settings → Secrets and variables → Actions
2. Добавьте следующие секреты:
   - `DOCKER_USERNAME` - ваш Docker Hub username
   - `DOCKER_PASSWORD` - ваш Docker Hub password/token

## Создание релизов

### 1. Создайте тег
```bash
git tag -a v1.0.0 -m "Release version 1.0.0"
git push origin v1.0.0
```

### 2. Создайте релиз на GitHub
- Перейдите в Releases
- Нажмите "Create a new release"
- Выберите тег `v1.0.0`
- Добавьте описание релиза
- Приложите файлы (опционально)

## Продвижение проекта

### 1. Добавьте в профиль
- Обновите свой GitHub профиль
- Добавьте проект в pinned repositories

### 2. Создайте Issues
- Добавьте несколько issues с метками "good first issue"
- Создайте issue с планами развития

### 3. Создайте Discussions
- Создайте обсуждения для вопросов и предложений
- Добавьте FAQ

### 4. Поделитесь в социальных сетях
- Twitter/LinkedIn с хештегами #MachineLearning #Python #Docker
- Reddit в соответствующих сообществах
- Dev.to или Medium с статьей о проекте

## Мониторинг

### 1. Настройте уведомления
- Перейдите в Settings → Notifications
- Настройте уведомления о новых issues, PR, releases

### 2. Используйте GitHub Insights
- Перейдите в Insights → Traffic
- Отслеживайте просмотры, клоны, звезды

### 3. Анализируйте код
- Используйте GitHub Code scanning
- Настройте Dependabot для обновления зависимостей

## Полезные ссылки

- [GitHub Docs](https://docs.github.com/)
- [Creating a good README](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes)
- [GitHub Actions](https://docs.github.com/en/actions)
- [Docker Hub](https://hub.docker.com/)
