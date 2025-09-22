# Product Item API

A RESTful API built with FastAPI for managing product items with full CRUD operations. This project follows SOLID principles and Python best practices.

## Features

- ✅ Complete CRUD operations for ProductItem entities
- ✅ UUID-based primary keys
- ✅ SQLite database (no external database required)
- ✅ Input validation using Pydantic
- ✅ Proper error handling and HTTP status codes
- ✅ Search functionality with filters
- ✅ Pagination support
- ✅ SOLID principles implementation
- ✅ Repository pattern for data access
- ✅ Service layer for business logic
- ✅ Auto-generated API documentation

## Quick Start

### Prerequisites
- Python 3.8 or higher
- pip

### Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd item-details-api
```

2. Create and activate virtual environment (recommended):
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

4. Run the application:
```bash
# Using the run script
python run.py

# Or directly
python -m app.main
```

The API will be available at `http://localhost:8000`

### API Documentation

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## API Endpoints

### Products

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/products/` | Get all products (with pagination) |
| POST | `/products/` | Create a new product |
| GET | `/products/{id}` | Get product by ID |
| PUT | `/products/{id}` | Update product |
| DELETE | `/products/{id}` | Delete product |
| GET | `/products/search/` | Search products with filters |

### Other Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | API information |
| GET | `/health` | Health check |

## Example Usage

### Create a Product
```bash
curl -X POST "http://localhost:8000/products/" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "MacBook Pro",
    "description": "Apple MacBook Pro 16-inch",
    "price": "2499.99",
    "available_quantity": 5
  }'
```

### Get All Products
```bash
curl -X GET "http://localhost:8000/products/"
```

### Search Products
```bash
curl -X GET "http://localhost:8000/products/search/?name=macbook&min_price=2000"
```

## Data Model

### ProductItem
```json
{
  "id": "uuid",
  "name": "string (required, 1-255 characters)",
  "description": "string (optional, max 1000 characters)",
  "price": "decimal (required, > 0)",
  "available_quantity": "integer (required, >= 0)"
}
```

## Project Structure

```
item-details-api/
├── app/
│   ├── main.py                    # FastAPI application
│   ├── models/                    # Pydantic models
│   ├── repositories/              # Data access layer
│   ├── services/                  # Business logic layer
│   ├── api/                       # API endpoints
│   └── database/                  # Database configuration
├── requirements.txt
├── README.md
└── AI_HELPER.md                   # Documentation for AI agents
```

## Architecture

This project follows a clean architecture pattern with clear separation of concerns:

- **Models**: Pydantic models for data validation
- **Repositories**: Data access layer (Repository pattern)
- **Services**: Business logic layer
- **API**: HTTP endpoints and request/response handling
- **Database**: SQLite database configuration

## Development

### Running in Development Mode
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### Code Quality
The project follows Python best practices:
- Type hints throughout
- Pydantic for data validation
- Proper error handling
- SOLID principles
- Clean architecture

## License

This project is licensed under the MIT License.
