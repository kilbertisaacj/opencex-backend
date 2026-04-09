# OpenCEX Backend (Local Development Setup)

## 📌 Overview

This repository contains the backend service of the OpenCEX crypto exchange platform.
It is built using **Django** and supports trading, wallets, and asynchronous processing via Celery.

---

## 🛠 Tech Stack

* Python 3.8
* Django
* PostgreSQL
* Redis
* RabbitMQ
* Celery

---

## ⚙️ Prerequisites

Make sure the following are installed:

* Python 3.8+
* pip
* Docker
* Git

---

## 🚀 Setup Instructions (Local Development)

### 1. Clone Repository

```bash
git clone https://github.com/kilbertisaacj/opencex-backend.git
cd backend
```

---

### 2. Create Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate
```

---

### 3. Install Dependencies

```bash
pip install setuptools==40
pip install -r requirements.txt
```

---

### 4. Configure Environment Variables

Create a `.env` file:

```bash
nano .env
```

Add:

```env
DEBUG=True
SECRET_KEY=your-secret-key

DB_NAME=opencex
DB_USER=opencex
DB_PASS=opencex
DB_HOST=localhost
DB_PORT=5432

REDIS_HOST=localhost
REDIS_PORT=6379

AMQP_HOST=localhost
AMQP_PORT=5672
AMQP_USER=guest
AMQP_PASS=guest
```

---

### 5. Run Required Services (Docker)

#### PostgreSQL

```bash
docker run -d --name postgres -p 5432:5432 \
-e POSTGRES_DB=opencex \
-e POSTGRES_USER=opencex \
-e POSTGRES_PASSWORD=opencex postgres:14
```

#### Redis

```bash
docker run -d --name redis -p 6379:6379 redis
```

#### RabbitMQ

```bash
docker run -d --name rabbitmq -p 5672:5672 rabbitmq:3-management
```

---

### 6. Apply Migrations

```bash
python manage.py migrate
```

---

### 7. Create Superuser

```bash
python manage.py createsuperuser
```

---

### 8. Run Server

```bash
python manage.py runserver
```

Access:

```
http://127.0.0.1:8000
```

---

### 9. Run Celery Worker (Optional)

```bash
celery -A exchange worker -l info
```

---

## 📂 Project Structure

```
backend/
 ├── exchange/
 ├── apps/
 ├── manage.py
 ├── requirements.txt
```

---

## 🔗 Services

| Service    | URL / Port             |
| ---------- | ---------------------- |
| Backend    | http://127.0.0.1:8000  |
| PostgreSQL | localhost:5432         |
| Redis      | localhost:6379         |
| RabbitMQ   | http://localhost:15672 |

---

## ⚠️ Notes

* Do not commit `.env` file
* Ensure Docker services are running before starting backend
* This setup is for development only

---

## 📧 Maintainer

Kilbert Isaac
