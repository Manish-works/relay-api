# Relay API

A Reddit-inspired REST API built with FastAPI, PostgreSQL, and SQLAlchemy. The project provides user authentication, post management, voting, commenting, and database migrations while following a modular backend architecture.

## Features

* JWT-based authentication
* Secure password hashing
* User registration and login
* Create, read, update, and delete posts
* Ownership-based authorization
* Vote and unvote posts
* Create, retrieve, update, and delete comments
* PostgreSQL database integration
* Database migrations with Alembic
* Environment variable configuration
* Request and response validation with Pydantic

## Tech Stack

* Python
* FastAPI
* PostgreSQL
* SQLAlchemy
* Alembic
* Pydantic
* JWT Authentication
* Passlib (bcrypt)

## API Modules

### Authentication

* User registration
* User login
* JWT token generation and verification

### Users

* Create users
* Retrieve user information

### Posts

* Create posts
* Retrieve posts
* Update posts
* Delete posts

### Votes

* Vote on posts
* Remove votes

### Comments

* Create comments
* Retrieve comments
* Update comments
* Delete comments

## Project Structure

```text
relay-api/
│
├── app/
│   ├── routers/
│   ├── config.py
│   ├── database.py
│   ├── models.py
│   ├── oauth2.py
│   ├── schemas.py
│   ├── utils.py
│   └── main.py
│
├── alembic/
├── .env.example
├── .gitignore
├── alembic.ini
├── requirements.txt
├── LICENSE
└── README.md
```

## Installation

### Clone the repository

```bash
git clone https://github.com/Manish-works/relay-api.git
cd relay-api
```

### Create and activate a virtual environment

```bash
python -m venv venv
```

Windows:

```bash
venv\Scripts\activate
```

Linux / macOS:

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

### Run database migrations

```bash
alembic upgrade head
```

### Start the server

```bash
uvicorn app.main:client --reload
```

The API will be available at:

```text
http://127.0.0.1:8000
```

Interactive documentation:

```text
http://127.0.0.1:8000/docs
```

## Learning Objectives

This project was built to practice and understand:

* REST API design
* Database modeling and relationships
* Authentication and authorization
* SQLAlchemy ORM
* Database migrations with Alembic
* Backend application structure
* PostgreSQL integration
* Environment-based configuration

## Future Improvements

* Vote counts on posts
* Comment counts on posts
* Pagination improvements
* Search enhancements
* Automated testing

## License

This project is licensed under the MIT License.
