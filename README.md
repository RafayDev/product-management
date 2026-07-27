# Product Management API

A simple FastAPI project for product CRUD with **SQLModel** (easy ORM) and **Alembic** migrations.

## Folder structure

```
product-management/
├── app/
│   ├── main.py          # FastAPI app entry point
│   ├── config.py        # Settings
│   ├── database.py      # DB engine & session
│   ├── models/          # SQLModel table models
│   ├── schemas/         # Request/response schemas
│   ├── crud/            # Database operations
│   └── routers/         # API routes
├── alembic/             # Migration scripts
├── alembic.ini
├── requirements.txt
└── .env.example
```

## Setup

### 1. PostgreSQL

Create a database in PostgreSQL (pgAdmin, psql, or any client):

```sql
CREATE DATABASE product_management;
```

### 2. Project setup

```bash
# Create virtual environment
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # Linux/Mac

# Install dependencies
pip install -r requirements.txt

# Copy env file and set your PostgreSQL credentials
copy .env.example .env
```

Edit `.env` with your PostgreSQL credentials:

```env
DATABASE_HOST=localhost
DATABASE_PORT=5432
DATABASE_USER=postgres
DATABASE_PASSWORD=your_password
DATABASE_NAME=product_management
```

Special characters in the password (like `@`) are handled automatically.

```bash
# Run migrations
alembic upgrade head

# Start server
uvicorn app.main:app --reload
```

API docs: http://127.0.0.1:8000/docs

## Migration commands

```bash
# Apply all migrations
alembic upgrade head

# Rollback last migration
alembic downgrade -1

# Create a new migration after model changes
alembic revision --autogenerate -m "describe your change"

# Check current migration version
alembic current
```

## API endpoints

| Method | Endpoint           | Description      |
|--------|--------------------|------------------|
| GET    | /products/         | List products    |
| GET    | /products/{id}     | Get one product  |
| POST   | /products/         | Create product   |
| PUT    | /products/{id}     | Update product   |
| DELETE | /products/{id}     | Delete product   |
| GET    | /health            | Health check     |

## Example request

```bash
curl -X POST http://127.0.0.1:8000/products/ \
  -H "Content-Type: application/json" \
  -d "{\"name\": \"Laptop\", \"description\": \"Gaming laptop\", \"price\": 999.99, \"stock\": 10}"
```
