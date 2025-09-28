# Product Item API

A modern API built with **FastAPI** that allows users to manage their product inventory with secure authentication.

## Features

- Complete CRUD operations for ProductItem entities
- User authentication with JWT tokens
- Vendor ownership for product items
- Search functionality with filters
- Auto-generated API documentation
- SQLite database (no external setup required)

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

2. Setup environment:
```bash
# Easy way: Use the activation script
./activate.sh

# Manual way:
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install --upgrade pip
pip install -r requirements.txt
```

3. Run the application:
```bash
python run.py
```

The API will be available at `http://localhost:8000`

### API Documentation
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## Authentication

1. **Register** a new user with `/users/register`
2. **Login** with `/users/login` to get a JWT token
3. **Include the token** in the `Authorization` header for protected endpoints:
   ```
   Authorization: Bearer YOUR_JWT_TOKEN
   ```

## API Endpoints

### Products

| Method | Endpoint | Description | Auth Required |
|--------|----------|-------------|---------------|
| GET | `/products/` | Get all products | No |
| POST | `/products/` | Create a new product | Yes |
| GET | `/products/{id}` | Get product by ID | No |
| PUT | `/products/{id}` | Update product | Yes |
| DELETE | `/products/{id}` | Delete product | Yes |
| GET | `/products/search/` | Search products with filters | No |
| GET | `/products/my-products/` | Get products owned by current user | Yes |

### Users

| Method | Endpoint | Description | Auth Required |
|--------|----------|-------------|---------------|
| POST | `/users/register` | Register new user | No |
| POST | `/users/login` | Login user | No |
| GET | `/users/me` | Get current user profile | Yes |
| GET | `/users/{id}` | Get user by ID | Yes |
| GET | `/users/` | Get all users | Yes |
| PUT | `/users/me` | Update current user | Yes |
| PUT | `/users/{id}` | Update user by ID | Yes |
| DELETE | `/users/{id}` | Delete user | Yes |
| GET | `/users/search/` | Search users by name | Yes |

### System

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | API information |
| GET | `/health` | Health check |

## Technical Strategy

### Technology Stack

- **Python 3.8+** with **FastAPI** framework
- **SQLite** database with raw SQL queries
- **Pydantic** for data validation and serialization
- **JWT** authentication using `python-jose`
- **SHA256** password hashing

### Architecture
- Clean Architecture pattern
- Repository pattern for data access
- Service layer for business logic
- RESTful API design

### Project Structure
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

### GenAI Development Tool

Cursor was chosen as a GenAI tool for API implementation because it significantly 
accelerated development and improved code quality. The tool enabled the rapid 
translation of requirements into functional code, generating multiple layers 
simultaneously, such as models, repositories, services, and API endpoints. This 
accelerated implementation reduced the time required to move from design to a 
working solution. Cursor also proved valuable in problem resolution, as it quickly 
identified and assisted in fixing technical issues, including compatibility 
challenges with Pydantic v2 and database schema migrations, which could otherwise 
have slowed down development.

## Development

### Running in Development Mode
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```
