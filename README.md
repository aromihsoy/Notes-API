# Notes API

A private REST API for personal notes, built with Django and Django REST Framework. Each user can only access their own notes, authenticated via JWT. Fully containerized with Docker and PostgreSQL.

## Features

- **JWT authentication** — register, obtain and refresh access/refresh tokens
- **Private notes** — users only ever see and modify their own notes (enforced at the queryset level)
- **Full CRUD** for notes via a DRF `ModelViewSet`
- **Filtering & search** — filter notes by status (`is_done`) and full-text search across title and content
- **Pagination** — paginated list responses (10 per page by default)
- **Interactive API docs** — auto-generated Swagger UI via drf-spectacular
- **Tested** — pytest suite covering authentication, privacy, password validation, and filtering
- **Environment-based config** — secrets and settings kept out of the codebase

## Tech stack

- Python 3.13, Django 6, Django REST Framework
- PostgreSQL 17
- JWT auth (`djangorestframework-simplejwt`)
- `django-filter`, `drf-spectacular`
- Docker & Docker Compose
- pytest, pytest-django

## Getting started

### Prerequisites

- Docker and Docker Compose installed

### Setup

1. Clone the repository:

   ```bash
   git clone https://github.com/aromihsoy/Notes-API.git
   cd Notes-API
   ```

2. Create a `.env` file in the project root, based on `.env.example`:

   ```bash
   cp .env.example .env
   ```

   Then edit `.env` and set your own values (at minimum a real `SECRET_KEY`).

3. Build and start the containers:

   ```bash
   docker compose up -d --build
   ```

4. Apply migrations and create a superuser:

   ```bash
   docker compose exec web python manage.py migrate
   docker compose exec web python manage.py createsuperuser
   ```

The API is now running at `http://localhost:8000/`.

## API documentation

Interactive Swagger UI is available at:

```
http://localhost:8000/api/docs/
```

The raw OpenAPI schema is served at `http://localhost:8000/api/schema/`.

## Main endpoints

| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| POST | `/api/register/` | Register a new user | No |
| POST | `/api/token/` | Obtain access & refresh tokens | No |
| POST | `/api/token/refresh/` | Refresh an access token | No |
| GET | `/api/notes/` | List your notes (paginated) | Yes |
| POST | `/api/notes/` | Create a note | Yes |
| GET | `/api/notes/{id}/` | Retrieve one of your notes | Yes |
| PUT / PATCH | `/api/notes/{id}/` | Update a note | Yes |
| DELETE | `/api/notes/{id}/` | Delete a note | Yes |

### Filtering and search

```
GET /api/notes/?is_done=true        # only completed notes
GET /api/notes/?search=groceries    # search in title and content
GET /api/notes/?page=2              # second page of results
```

## Authentication

1. Register via `POST /api/register/` with a `username` and `password`. Passwords are validated against Django's password validators.
2. Obtain tokens via `POST /api/token/` with the same credentials.
3. Send the access token in the `Authorization` header on protected requests:

   ```
   Authorization: Bearer <access_token>
   ```

## Running tests

```bash
docker compose exec web pytest
```

## License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.
