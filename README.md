# Crop Science API

REST API for crop science.


## Setup

```bash
poetry install

poetry run python manage.py runserver
```

## API Endpoints

### Authentication

| Endpoint                  | Method | Description             |
|---------------------------|--------|-------------------------|
| `/api/auth/register`      | POST   | User registration       |
| `/api/auth/login`         | POST   | Obtain JWT tokens       |
| `/api/auth/logout`        | POST   | Blacklist refresh token |
| `/api/auth/token/refresh` | POST   | Refresh access token    |

### Crops

| Endpoint                    | Method             | Description                     |
|-----------------------------|--------------------|---------------------------------|
| `/api/crop-categories`      | GET, POST          | List/create categories          |
| `/api/crop-categories/{id}` | GET, PUT, DELETE   | Category detail/update/delete   |
| `/api/crops`                | GET, POST          | List/create crops (filterable)  |
| `/api/crops/{id}`           | GET, PUT, DELETE   | Crop detail/update/delete       |

Crops support filtering, search, ordering, and pagination. 

Swagger UI `http://localhost:8000/api/docs/`

## Running Tests

```bash
poetry run pytest
```

## Linting

```bash
poetry run ruff check .
poetry run ruff format .
```
