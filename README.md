# CineCinema

Система онлайн-бронирования билетов для кинотеатра, состоящая из фронтенд-приложения (React) и бэкенд-сервера (Python FastAPI). Для работы требуется Docker, Node.js и Python 3.9+.

![React](https://img.shields.io/badge/React-20232A?style=for-the-badge&logo=react&logoColor=61DAFB)
![TypeScript](https://img.shields.io/badge/TypeScript-007ACC?style=for-the-badge&logo=typescript&logoColor=white)
![Chakra UI](https://img.shields.io/badge/Chakra%20UI-319795?style=for-the-badge&logo=chakra-ui&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-005571?style=for-the-badge&logo=fastapi)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![Nginx](https://img.shields.io/badge/Nginx-009639?style=for-the-badge&logo=nginx&logoColor=white)
![Redis](https://img.shields.io/badge/Redis-DC382D?style=for-the-badge&logo=redis&logoColor=white)
![Effector](https://img.shields.io/badge/Effector-6D2E8C?style=for-the-badge&logo=)
![SQLAlchemy](https://img.shields.io/badge/-SQLAlchemy-323330?style=for-the-badge&logo=sqlalchemy&logoColor=CE563D)
![Docker](https://img.shields.io/badge/MySQL-285e87?style=for-the-badge&logo=mysql&logoColor=white)

## Архитектура Backend

Backend-приложение CineCinema построено на основе **слоистой архитектуры (Layered Architecture)** с использованием принципов разделения ответственности и слабой связанности компонентов.

Приложение разделено на независимые слои, каждый из которых отвечает за определённую часть системы. Такой подход позволяет изолировать бизнес-логику от обработки HTTP-запросов и деталей взаимодействия с базой данных.

### Общая схема архитектуры

```mermaid
flowchart TB
    Client(["HTTP Client"])
    
    Endpoint["Endpoint<br/>FastAPI Router"]
    Service["Service<br/>Business Logic"]
    Repository["Repository<br/>Data Access"]
    Model["SQLAlchemy Model<br/>ORM Mapping"]
    DB[("Database")]

    Client -->|"HTTP Request"| Endpoint
    Endpoint -->|"Вызов метода"| Service
    Service -->|"Запрос / Команда"| Repository
    Repository -->|"ORM Operations"| Model
    Model --> DB

    DB -.->|"Результат"| Model
    Model -.-> Repository
    Repository -.-> Service
    Service -.-> Endpoint
    Endpoint -.->|"HTTP Response"| Client

    classDef presentation fill:#1d4ed8,color:#fff,stroke:#3b82f6
    classDef business fill:#6d28d9,color:#fff,stroke:#8b5cf6
    classDef data fill:#047857,color:#fff,stroke:#10b981
    classDef persistence fill:#475569,color:#fff,stroke:#94a3b8

    class Endpoint presentation
    class Service business
    class Repository data
    class Model,DB persistence
```

### Архитектурные слои

| Слой | Ответственность |
|---|---|
| **Endpoint** | Обрабатывает HTTP-запросы, валидирует входящие данные, вызывает сервисы и формирует HTTP-ответы. |
| **Service** | Содержит бизнес-логику приложения, координирует операции и обеспечивает выполнение бизнес-правил. |
| **Repository** | Инкапсулирует взаимодействие с базой данных, построение запросов и операции сохранения данных. |
| **SQLAlchemy Model** | Описывает сущности базы данных, связи между ними и ORM-сопоставление. |

### Основные принципы проектирования

- **Separation of Concerns (Разделение ответственности)** — каждый слой имеет чётко определённую область ответственности.
- **Single Responsibility (Единственная ответственность)** — компоненты сосредоточены на выполнении конкретных задач.
- **Low Coupling (Слабая связанность)** — бизнес-логика не зависит напрямую от HTTP-обработки и деталей реализации базы данных.
- **Maintainability (Сопровождаемость)** — изменения в одном слое оказывают минимальное влияние на остальные компоненты.
- **Testability (Тестируемость)** — бизнес-логику и работу с данными можно тестировать независимо друг от друга.

### Жизненный цикл запроса (Request Lifecycle)

Типичный HTTP-запрос проходит следующую последовательность:

1. **Endpoint** принимает HTTP-запрос и выполняет валидацию входящих данных.
2. **Service** обрабатывает запрос и выполняет необходимую бизнес-логику.
3. **Repository** выполняет необходимые операции с базой данных.
4. **SQLAlchemy Model** представляет сущности базы данных, участвующие в операциях хранения и получения данных.
5. Результат последовательно возвращается через предыдущие слои и преобразуется в HTTP-ответ.

### Преимущества архитектуры

Используемый подход обеспечивает:

- Чёткое разделение бизнес-логики и инфраструктурного кода.
- Упрощение разработки и добавления новых функциональных возможностей.
- Возможность изменять реализацию доступа к данным без существенного изменения бизнес-логики.
- Удобство модульного тестирования отдельных компонентов.
- Повышение читаемости и предсказуемости кодовой базы.

**CineCinema** использует данную архитектуру как основу для дальнейшего развития backend-приложения, сохраняя структурированность, расширяемость и удобство сопровождения проекта.

## Запуск тестовой среды

### Предварительные требования
1. Установите [Docker](https://docs.docker.com/get-docker/)
2. Установите [Node.js](https://nodejs.org/) (v16+)
3. Установите [Python](https://www.python.org/downloads/) (3.9+)

### Шаги запуска

#### 1. Запуск инфраструктуры
```bash
docker compose up -d mysql_service redis
```
#### 2. Запуск фронтенда
```bash
cd cinefrontend
npm install
npm start
```
Фронтенд будет доступен по адресу: http://localhost:3000

#### 3. Запуск бэкенда
```bash
cd ../backend
python -m venv venv

# Активация окружения для Windows
.\venv\Scripts\activate

# Активация окружения для Linux/MacOS
source venv/bin/activate // Linux/MacOS

pip install -r requirements.txt
python main.py
```

Бэкенд будет доступен по адресу: http://localhost:8000

## Важные примечания
Redis используется для хранения СМС-кодов авторизации и регистрации
Для остановки Docker-контейнеров выполните:

```bash
docker compose down
```

## Структура проекта
```
CineCinema/
├── cinefrontend/    # React-приложение
├── backend/         # FastAPI сервер
├── docker-compose.yml # Конфигурация Docker
└── ...              # Другие компоненты
```
