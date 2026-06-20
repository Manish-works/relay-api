# Relay API

A Reddit-inspired REST API built with FastAPI, PostgreSQL, and SQLAlchemy.

## Features

* JWT Authentication
* User Registration & Login
* CRUD Operations for Posts
* Voting System
* Comment System
* PostgreSQL Database
* Alembic Migrations
* Environment Variable Configuration

## Tech Stack

* Python
* FastAPI
* PostgreSQL
* SQLAlchemy
* Alembic
* Pydantic
* JWT

## Installation

### Clone the repository

```bash
git clone https://github.com/Manish-works/relay-api.git
cd relay-api
```

### Create a virtual environment

```bash
python -m venv venv
```

### Activate the virtual environment

Windows:

```bash
venv\Scripts\activate
```

Linux/macOS:

```bash
source venv/bin/activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Create a `.env` file

```env
DATABASE_HOSTNAME=
DATABASE_PORT=
DATABASE_NAME=
DATABASE_USERNAME=
DATABASE_PASSWORD=

SECRET_KEY=
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=60
```

### Run migrations

```bash
alembic upgrade head
```

### Start the server

```bash
uvicorn app.main:app --reload
```

### API Documentation

Swagger UI:

```text
http://127.0.0.1:8000/docs
```

## License

MIT License
