# 🚀 Real-Time Log Analytics Pipeline

A real-time data pipeline built with Apache Kafka, Python, and PostgreSQL.

## 📐 Architecture

Log Producer → Kafka Topic → Consumer → PostgreSQL → Live Dashboard
→ Alert System

## ⚙️ Tech Stack

- **Apache Kafka** — real-time message streaming
- **Python** — producer, consumer, dashboard
- **PostgreSQL** — persistent log storage
- **Docker** — containerized infrastructure

## 🚀 How to Run

### 1. Start infrastructure

```bash
docker compose up -d
```

### 2. Setup database

```bash
pip install kafka-python psycopg2-binary
python setup_db.py
```

### 3. Run the pipeline

```bash
# Terminal 1 - Producer
python producer.py

# Terminal 2 - Consumer
python consumer.py

# Terminal 3 - Dashboard
python dashboard.py
```

## ✨ Features

- Real-time log streaming via Kafka
- Color-coded log levels (INFO / WARN / ERROR)
- Smart alert system using sliding window algorithm
- PostgreSQL storage for all logs and alerts
- Live terminal dashboard with error rate tracking
