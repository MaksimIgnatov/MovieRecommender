# 🚀 Развертывание MovieRecommender

## Docker развертывание

### Локальное развертывание

```bash
# Клонируйте репозиторий
git clone https://github.com/yourusername/MovieRecommender.git
cd MovieRecommender

# Запустите с Docker Compose
docker-compose up --build

# Или используйте скрипт
python docker_scripts.py compose
```

### Продакшн развертывание

```bash
# Соберите образ
docker build -t movie-recommender:latest .

# Запустите контейнер
docker run -d \
  --name movie-recommender \
  -p 8888:8888 \
  -v $(pwd)/data:/app/data \
  -v $(pwd)/plots:/app/plots \
  -v $(pwd)/results:/app/results \
  movie-recommender:latest
```

### Docker Compose для продакшна

```yaml
version: '3.8'

services:
  movie-recommender:
    image: movie-recommender:latest
    container_name: movie-recommender-prod
    restart: unless-stopped
    ports:
      - "8888:8888"
    volumes:
      - ./data:/app/data
      - ./plots:/app/plots
      - ./results:/app/results
    environment:
      - PYTHONPATH=/app
      - PYTHONUNBUFFERED=1
    healthcheck:
      test: ["CMD", "python", "-c", "import sys; sys.exit(0)"]
      interval: 30s
      timeout: 10s
      retries: 3
```

## Облачное развертывание

### AWS ECS

1. **Создайте ECS кластер:**
```bash
aws ecs create-cluster --cluster-name movie-recommender
```

2. **Создайте task definition:**
```json
{
  "family": "movie-recommender",
  "networkMode": "awsvpc",
  "requiresCompatibilities": ["FARGATE"],
  "cpu": "512",
  "memory": "1024",
  "executionRoleArn": "arn:aws:iam::account:role/ecsTaskExecutionRole",
  "containerDefinitions": [
    {
      "name": "movie-recommender",
      "image": "yourusername/movie-recommender:latest",
      "portMappings": [
        {
          "containerPort": 8888,
          "protocol": "tcp"
        }
      ],
      "essential": true,
      "logConfiguration": {
        "logDriver": "awslogs",
        "options": {
          "awslogs-group": "/ecs/movie-recommender",
          "awslogs-region": "us-east-1",
          "awslogs-stream-prefix": "ecs"
        }
      }
    }
  ]
}
```

3. **Создайте сервис:**
```bash
aws ecs create-service \
  --cluster movie-recommender \
  --service-name movie-recommender-service \
  --task-definition movie-recommender:1 \
  --desired-count 1 \
  --launch-type FARGATE \
  --network-configuration "awsvpcConfiguration={subnets=[subnet-12345],securityGroups=[sg-12345],assignPublicIp=ENABLED}"
```

### Google Cloud Run

1. **Соберите образ:**
```bash
gcloud builds submit --tag gcr.io/PROJECT_ID/movie-recommender
```

2. **Разверните сервис:**
```bash
gcloud run deploy movie-recommender \
  --image gcr.io/PROJECT_ID/movie-recommender \
  --platform managed \
  --region us-central1 \
  --allow-unauthenticated
```

### Azure Container Instances

1. **Создайте группу контейнеров:**
```bash
az container create \
  --resource-group myResourceGroup \
  --name movie-recommender \
  --image yourusername/movie-recommender:latest \
  --cpu 1 \
  --memory 1 \
  --ports 8888 \
  --dns-name-label movie-recommender
```

## Kubernetes развертывание

### Создайте deployment.yaml:

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: movie-recommender
spec:
  replicas: 1
  selector:
    matchLabels:
      app: movie-recommender
  template:
    metadata:
      labels:
        app: movie-recommender
    spec:
      containers:
      - name: movie-recommender
        image: yourusername/movie-recommender:latest
        ports:
        - containerPort: 8888
        resources:
          requests:
            memory: "512Mi"
            cpu: "250m"
          limits:
            memory: "1Gi"
            cpu: "500m"
        volumeMounts:
        - name: data-volume
          mountPath: /app/data
        - name: plots-volume
          mountPath: /app/plots
        - name: results-volume
          mountPath: /app/results
      volumes:
      - name: data-volume
        persistentVolumeClaim:
          claimName: data-pvc
      - name: plots-volume
        persistentVolumeClaim:
          claimName: plots-pvc
      - name: results-volume
        persistentVolumeClaim:
          claimName: results-pvc
---
apiVersion: v1
kind: Service
metadata:
  name: movie-recommender-service
spec:
  selector:
    app: movie-recommender
  ports:
  - port: 80
    targetPort: 8888
  type: LoadBalancer
```

### Примените конфигурацию:

```bash
kubectl apply -f deployment.yaml
```

## Мониторинг и логирование

### Prometheus + Grafana

1. **Добавьте метрики в приложение:**
```python
from prometheus_client import Counter, Histogram, start_http_server

# Метрики
REQUEST_COUNT = Counter('movie_recommender_requests_total', 'Total requests')
REQUEST_DURATION = Histogram('movie_recommender_request_duration_seconds', 'Request duration')

# В main.py
start_http_server(8000)  # Prometheus метрики на порту 8000
```

2. **Настройте Prometheus:**
```yaml
# prometheus.yml
global:
  scrape_interval: 15s

scrape_configs:
  - job_name: 'movie-recommender'
    static_configs:
      - targets: ['movie-recommender:8000']
```

### ELK Stack

1. **Настройте логирование:**
```python
import logging
from pythonjsonlogger import jsonlogger

# В config.py
LOGGING_CONFIG = {
    'version': 1,
    'disable_existing_loggers': False,
    'formatters': {
        'json': {
            'format': '%(asctime)s %(name)s %(levelname)s %(message)s',
            'class': 'pythonjsonlogger.jsonlogger.JsonFormatter'
        }
    },
    'handlers': {
        'console': {
            'class': 'logging.StreamHandler',
            'formatter': 'json'
        }
    },
    'root': {
        'level': 'INFO',
        'handlers': ['console']
    }
}
```

## Безопасность

### Docker Security

1. **Используйте non-root пользователя:**
```dockerfile
# В Dockerfile
RUN useradd -m -u 1000 appuser
USER appuser
```

2. **Сканируйте образы на уязвимости:**
```bash
docker run --rm -v /var/run/docker.sock:/var/run/docker.sock \
  aquasec/trivy image movie-recommender:latest
```

### Kubernetes Security

1. **Используйте Security Context:**
```yaml
securityContext:
  runAsNonRoot: true
  runAsUser: 1000
  allowPrivilegeEscalation: false
  readOnlyRootFilesystem: true
```

2. **Настройте Network Policies:**
```yaml
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: movie-recommender-netpol
spec:
  podSelector:
    matchLabels:
      app: movie-recommender
  policyTypes:
  - Ingress
  - Egress
  ingress:
  - from:
    - namespaceSelector:
        matchLabels:
          name: monitoring
    ports:
    - protocol: TCP
      port: 8000
```

## Масштабирование

### Горизонтальное масштабирование

```yaml
# HPA для Kubernetes
apiVersion: autoscaling/v2
kind: HorizontalPodAutoscaler
metadata:
  name: movie-recommender-hpa
spec:
  scaleTargetRef:
    apiVersion: apps/v1
    kind: Deployment
    name: movie-recommender
  minReplicas: 1
  maxReplicas: 10
  metrics:
  - type: Resource
    resource:
      name: cpu
      target:
        type: Utilization
        averageUtilization: 70
```

### Вертикальное масштабирование

```yaml
# VPA для Kubernetes
apiVersion: autoscaling.k8s.io/v1
kind: VerticalPodAutoscaler
metadata:
  name: movie-recommender-vpa
spec:
  targetRef:
    apiVersion: apps/v1
    kind: Deployment
    name: movie-recommender
  updatePolicy:
    updateMode: "Auto"
```

## Backup и восстановление

### Backup данных

```bash
# Создайте backup скрипт
#!/bin/bash
DATE=$(date +%Y%m%d_%H%M%S)
docker exec movie-recommender tar -czf /tmp/backup_$DATE.tar.gz /app/data /app/results
docker cp movie-recommender:/tmp/backup_$DATE.tar.gz ./backup_$DATE.tar.gz
```

### Восстановление

```bash
# Восстановите из backup
docker cp backup_20240101_120000.tar.gz movie-recommender:/tmp/
docker exec movie-recommender tar -xzf /tmp/backup_20240101_120000.tar.gz -C /
```

## Troubleshooting

### Общие проблемы

1. **Контейнер не запускается:**
```bash
docker logs movie-recommender
docker exec -it movie-recommender bash
```

2. **Проблемы с памятью:**
```bash
docker stats movie-recommender
# Увеличьте memory limits в docker-compose.yml
```

3. **Проблемы с сетью:**
```bash
docker network ls
docker network inspect bridge
```

### Kubernetes проблемы

1. **Поды не запускаются:**
```bash
kubectl describe pod movie-recommender-xxx
kubectl logs movie-recommender-xxx
```

2. **Сервис недоступен:**
```bash
kubectl get services
kubectl get endpoints
kubectl describe service movie-recommender-service
```
