# 🍓 Strawberry Tasks — Backend (API)

The robust engine powering Strawberry Tasks. Built with Django and Django REST Framework, providing a secure and scalable RESTful API.

## 🔗 Frontend

This project also has a frontend client.

Repository:
👉 https://github.com/shuhratyuldashev/Strawberry-Tasks-frontend

Make sure the frontend is running to interact with the API.

### 🛠 Tech Stack

* Language: Python 3.10+
* Framework: Django 4.2+
* Toolkit: Django REST Framework
* Auth: SimpleJWT (JSON Web Tokens)
* Database: PostgreSQL (Production) / SQLite (Development)

### 🛰 API Endpoints

#### Authentication

* POST /api/register/ - Create a new account.
* POST /api/login/ - Obtain JWT access & refresh tokens.
* POST /api/token/refresh/ - Refresh the access token.

#### Tasks

* GET /api/tasks/ - List all tasks for the authenticated user.
* POST /api/tasks/ - Create a new task.
* PATCH /api/tasks/{id}/ - Partially update a task (status, priority, title).
* DELETE /api/tasks/{id}/ - Remove a task.

### 🚀 Setup Instructions

#### Virtual Environment

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

#### Install Requirements

```bash
pip install -r requirements.txt
```

#### Database Migrations

```bash
python manage.py migrate
```

#### Run Server

```bash
python manage.py runserver
```

### 🔒 Security

All task endpoints are protected by IsAuthenticated permissions. Users can only view, edit, or delete tasks that they created (filtered via request.user).
