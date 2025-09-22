# AI Helper Documentation

## Project Overview
This is a FastAPI-based REST API for managing ProductItem entities with full CRUD operations. The project follows SOLID principles and Python best practices.

## Architecture

### Project Structure
```
item-details-api/
├── app/
│   ├── __init__.py
│   ├── main.py                    # FastAPI application entry point
│   ├── models/
│   │   ├── __init__.py
│   │   └── product_item.py        # Pydantic models for ProductItem
│   ├── repositories/
│   │   ├── __init__.py
│   │   ├── base_repository.py     # Abstract base repository
│   │   └── product_item_repository.py  # ProductItem repository implementation
│   ├── services/
│   │   ├── __init__.py
│   │   └── product_item_service.py     # Business logic layer
│   ├── api/
│   │   ├── __init__.py
│   │   └── product_item_router.py      # API endpoints
│   └── database/
│       ├── __init__.py
│       ├── connection.py               # SQLite database configuration
│       ├── sql_statements.py          # All SQL queries organized
│       ├── seed_data.py               # Sample data for seeding
│       └── db_manager.py              # Database management utilities
├── venv/                          # Virtual environment (created by setup)
├── requirements.txt
├── run.py                         # Application startup script
├── test_api.py                    # API testing script
├── populate_db.py                 # Database population script
├── clear_db.py                    # Database clearing script
├── reset_db.py                    # Database reset script
├── activate.sh                    # Virtual environment activation script
├── .gitignore                     # Git ignore file
├── README.md                      # Project documentation
└── AI_HELPER.md                   # AI agent documentation
```

### Design Patterns Used

1. **Repository Pattern**: Abstract data access layer
   - `BaseRepository[T]`: Generic abstract base class
   - `ProductItemRepository`: Concrete implementation for ProductItem

2. **Dependency Injection**: Service layer depends on repository interface
   - `ProductItemService` depends on `ProductItemRepository`

3. **SOLID Principles**:
   - **S**ingle Responsibility: Each class has one responsibility
   - **O**pen/Closed: Open for extension, closed for modification
   - **L**iskov Substitution: Repository implementations are substitutable
   - **I**nterface Segregation: Small, focused interfaces
   - **D**ependency Inversion: High-level modules don't depend on low-level modules

## Database Schema

### ProductItem Table
```sql
CREATE TABLE product_items (
    id TEXT PRIMARY KEY,           -- UUID as string
    name TEXT NOT NULL,            -- Product name (max 255 chars)
    description TEXT,              -- Optional description (max 1000 chars)
    price TEXT NOT NULL,           -- Decimal price stored as string
    available_quantity INTEGER NOT NULL,  -- Non-negative integer
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

## API Endpoints

### Base URL: `http://localhost:8000`

| Method | Endpoint | Description | Request Body | Response |
|--------|----------|-------------|--------------|----------|
| GET | `/` | API information | - | JSON |
| GET | `/health` | Health check | - | JSON |
| POST | `/products/` | Create product | ProductItemCreate | ProductItem |
| GET | `/products/{id}` | Get product by ID | - | ProductItem |
| GET | `/products/` | Get all products | - | List[ProductItem] |
| PUT | `/products/{id}` | Update product | ProductItemUpdate | ProductItem |
| DELETE | `/products/{id}` | Delete product | - | 204 No Content |
| GET | `/products/search/` | Search products | Query params | List[ProductItem] |

### Query Parameters for Search
- `name`: Partial name search (case-insensitive)
- `min_price`: Minimum price filter
- `max_price`: Maximum price filter

## Data Models

### ProductItemCreate
```python
{
    "name": "string (required, 1-255 chars)",
    "description": "string (optional, max 1000 chars)",
    "price": "decimal (required, > 0)",
    "available_quantity": "integer (required, >= 0)"
}
```

### ProductItemUpdate
```python
{
    "name": "string (optional, 1-255 chars)",
    "description": "string (optional, max 1000 chars)",
    "price": "decimal (optional, > 0)",
    "available_quantity": "integer (optional, >= 0)"
}
```

### ProductItem (Response)
```python
{
    "id": "uuid",
    "name": "string",
    "description": "string or null",
    "price": "decimal",
    "available_quantity": "integer"
}
```

## Business Rules

1. **Product Names**: Must be unique (case-insensitive)
2. **Price**: Must be greater than zero
3. **Quantity**: Cannot be negative
4. **Validation**: All input is validated using Pydantic models
5. **Error Handling**: Proper HTTP status codes and error messages

## Development Setup

### Prerequisites
- Python 3.8+
- pip

### Virtual Environment Setup (Recommended)
```bash
# Option 1: Use the activation script (creates venv if it doesn't exist)
./activate.sh

# Option 2: Manual setup
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
# On macOS/Linux:
source venv/bin/activate
# On Windows:
# venv\Scripts\activate

# Upgrade pip
pip install --upgrade pip

# Install dependencies
pip install -r requirements.txt
```

### Installation (Without Virtual Environment)
```bash
pip install -r requirements.txt
```

### Running the Application
```bash
# Activate virtual environment first (if using venv)
source venv/bin/activate

# Development server
python -m app.main

# Or using the run script
python run.py

# Or using uvicorn directly
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### Deactivating Virtual Environment
```bash
deactivate
```

### Virtual Environment Management
- **Location**: `venv/` directory in project root
- **Activation**: Always activate before running the application
- **Dependencies**: All packages are installed in the virtual environment
- **Isolation**: Prevents conflicts with system Python packages
- **Git**: Virtual environment is excluded from version control (see `.gitignore`)

### Database Management Scripts

The project includes several database management scripts:

#### **populate_db.py** - Populate database with sample data
```bash
python populate_db.py
```
- Populates database with 15 sample products
- Asks for confirmation if data already exists
- Shows sample of inserted data

#### **clear_db.py** - Clear all data from database
```bash
python clear_db.py
```
- Removes all data from the database
- Requires double confirmation for safety
- Keeps table structure intact

#### **reset_db.py** - Complete database reset
```bash
python reset_db.py
```
- Drops all tables and recreates them
- Populates with fresh sample data
- Requires double confirmation for safety

### API Documentation
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## Testing the API

### Create a Product
```bash
curl -X POST "http://localhost:8000/products/" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Laptop",
    "description": "High-performance laptop",
    "price": "1299.99",
    "available_quantity": 10
  }'
```

### Get All Products
```bash
curl -X GET "http://localhost:8000/products/"
```

### Search Products
```bash
curl -X GET "http://localhost:8000/products/search/?name=laptop&min_price=1000"
```

## Future Enhancements

1. **Database Migration**: Add Alembic for database migrations
2. **Authentication**: Add JWT-based authentication
3. **Caching**: Implement Redis caching
4. **Logging**: Add structured logging
5. **Testing**: Add unit and integration tests
6. **Docker**: Add Docker configuration
7. **Environment Configuration**: Add environment-based configuration
8. **Rate Limiting**: Add API rate limiting
9. **Validation**: Add more business rule validations
10. **Pagination**: Enhance pagination with metadata

## Common Issues and Solutions

1. **Database Connection**: SQLite file is created automatically
2. **UUID Validation**: Ensure UUIDs are properly formatted
3. **Decimal Precision**: Prices are stored as strings to maintain precision
4. **CORS**: Currently allows all origins (configure for production)

## Code Quality

- Type hints throughout the codebase
- Pydantic models for data validation
- Proper error handling with HTTP exceptions
- Context managers for database connections
- Abstract base classes for extensibility
- Dependency injection for testability
