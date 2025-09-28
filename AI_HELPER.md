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
│   │   ├── product_item.py        # Pydantic models for ProductItem
│   │   └── user.py                # Pydantic models for User
│   ├── repositories/
│   │   ├── __init__.py
│   │   ├── base_repository.py     # Abstract base repository
│   │   ├── product_item_repository.py  # ProductItem repository implementation
│   │   └── user_repository.py     # User repository implementation
│   ├── services/
│   │   ├── __init__.py
│   │   ├── product_item_service.py     # Business logic layer
│   │   ├── user_service.py        # User business logic
│   │   └── auth_service.py        # JWT authentication service
│   ├── api/
│   │   ├── __init__.py
│   │   ├── product_item_router.py      # ProductItem API endpoints
│   │   └── user_router.py         # User API endpoints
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
├── test_auth.py                   # Authentication testing script
├── test_vendor_auth.py            # Vendor association testing script
├── db_utils/                      # Database utility scripts
│   ├── clear_db.py               # Database clearing script
│   └── populate_db.py            # Database population script
├── setup_database.py              # Database setup script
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

### User Table
```sql
CREATE TABLE users (
    id TEXT PRIMARY KEY,           -- UUID as string
    name TEXT NOT NULL,            -- User full name
    email TEXT UNIQUE NOT NULL,    -- User email (unique)
    hashed_password TEXT NOT NULL, -- Bcrypt hashed password
    is_active BOOLEAN DEFAULT TRUE, -- Account status
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

### ProductItem Table (Updated with Vendor Association)
```sql
CREATE TABLE product_items (
    id TEXT PRIMARY KEY,           -- UUID as string
    name TEXT NOT NULL,            -- Product name (max 255 chars)
    description TEXT,              -- Optional description (max 1000 chars)
    price TEXT NOT NULL,           -- Decimal price stored as string
    available_quantity INTEGER NOT NULL,  -- Non-negative integer
    vendor_id TEXT NOT NULL,       -- Foreign key to users table
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (vendor_id) REFERENCES users(id) ON DELETE CASCADE
);
```

## API Endpoints

### Base URL: `http://localhost:8000`

#### **Product Endpoints**
| Method | Endpoint | Description | Request Body | Response | Auth Required |
|--------|----------|-------------|--------------|----------|---------------|
| GET | `/` | API information | - | JSON | No |
| GET | `/health` | Health check | - | JSON | No |
| POST | `/products/` | Create product | ProductItemCreate | ProductItem | Yes (vendor_id auto-assigned) |
| GET | `/products/{id}` | Get product by ID | - | ProductItem | No |
| GET | `/products/` | Get all products | - | List[ProductItem] | No |
| PUT | `/products/{id}` | Update product | ProductItemUpdate | ProductItem | Yes (vendor ownership required) |
| DELETE | `/products/{id}` | Delete product | - | 204 No Content | Yes (vendor ownership required) |
| GET | `/products/my-products/` | Get current vendor's products | - | List[ProductItem] | Yes |
| GET | `/products/search/` | Search products | Query params | List[ProductItem] | No |

#### **User Endpoints**
| Method | Endpoint | Description | Request Body | Response | Auth Required |
|--------|----------|-------------|--------------|----------|---------------|
| POST | `/users/register` | Register new user | UserCreate | User | No |
| POST | `/users/login` | Login user | UserLogin | Token | No |
| GET | `/users/me` | Get current user profile | - | User | Yes |
| GET | `/users/{id}` | Get user by ID | - | User | Yes |
| GET | `/users/` | Get all users | - | List[User] | Yes |
| PUT | `/users/me` | Update current user | UserUpdate | User | Yes |
| PUT | `/users/{id}` | Update user by ID | UserUpdate | User | Yes |
| DELETE | `/users/{id}` | Delete user | - | 204 No Content | Yes |
| GET | `/users/search/` | Search users by name | Query params | List[User] | Yes |
| PATCH | `/users/{id}/activate` | Activate user account | - | User | Yes |
| PATCH | `/users/{id}/deactivate` | Deactivate user account | - | User | Yes |

### Query Parameters for Search
- **Products**: `name`, `min_price`, `max_price`
- **Users**: `name` (partial match)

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

### UserCreate
```python
{
    "name": "string (required, 1-255 chars)",
    "email": "string (required, valid email)",
    "password": "string (required, min 8 chars, must contain uppercase, lowercase, digit)"
}
```

### UserLogin
```python
{
    "email": "string (required, valid email)",
    "password": "string (required)"
}
```

### User (Response)
```python
{
    "id": "uuid",
    "name": "string",
    "email": "string",
    "is_active": "boolean",
    "created_at": "datetime",
    "updated_at": "datetime"
}
```

### Token (Response)
```python
{
    "access_token": "string (JWT token)",
    "token_type": "string (default: 'bearer')"
}
```

## Business Rules

### Product Rules
1. **Product Names**: Must be unique (case-insensitive)
2. **Price**: Must be greater than zero
3. **Quantity**: Cannot be negative
4. **Validation**: All input is validated using Pydantic models
5. **Error Handling**: Proper HTTP status codes and error messages

### User Rules
1. **Email**: Must be unique and valid email format
2. **Password**: Must be at least 8 characters with uppercase, lowercase, and digit
3. **Name**: Cannot be empty or only whitespace
4. **Authentication**: JWT tokens required for protected endpoints
5. **Account Status**: Users can be activated/deactivated
6. **Password Security**: Passwords are hashed using SHA256 (simple hashing for personal projects)

### Vendor Association Rules
1. **Product Ownership**: Each product must have a vendor (user) who owns it
2. **Vendor Assignment**: vendor_id is automatically assigned from authenticated user
3. **Ownership Enforcement**: Only the vendor can update/delete their own products
4. **Product Names**: Must be unique within vendor's products (not globally)
5. **Cascade Delete**: When a vendor is deleted, their products are also deleted
6. **Authentication Required**: Product creation, update, and deletion require authentication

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
python db_utils/populate_db.py
```
- Populates database with 2 sample users and 15 sample products
- Asks for confirmation if data already exists
- Shows sample of inserted users and products
- Displays login credentials for testing

#### **clear_db.py** - Clear all data from database
```bash
python db_utils/clear_db.py
```
- Removes all data from the database
- Requires double confirmation for safety
- Keeps table structure intact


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

## Testing the Authentication System

### Register a User
```bash
curl -X POST "http://localhost:8000/users/register" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "John Doe",
    "email": "john.doe@example.com",
    "password": "SecurePass123"
  }'
```

### Login User
```bash
curl -X POST "http://localhost:8000/users/login" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "john.doe@example.com",
    "password": "SecurePass123"
  }'
```

### Access Protected Endpoint
```bash
# Use the access_token from login response
curl -X GET "http://localhost:8000/users/me" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

### Test Authentication System
```bash
python test_auth.py
```

### Test Vendor Association System
```bash
python test_vendor_auth.py
```

### Test Vendor System (Manual)
```bash
# 1. Start the server
python run.py

# 2. Register vendors
curl -X POST "http://localhost:8000/users/register" \
  -H "Content-Type: application/json" \
  -d '{"name": "Tech Vendor", "email": "vendor1@example.com", "password": "Vendor123"}'

# 3. Login and get token
curl -X POST "http://localhost:8000/users/login" \
  -H "Content-Type: application/json" \
  -d '{"email": "vendor1@example.com", "password": "Vendor123"}'

# 4. Create product (vendor_id auto-assigned)
curl -X POST "http://localhost:8000/products/" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -d '{"name": "Test Product", "description": "Test", "price": "99.99", "available_quantity": 10}'

# 5. Get vendor's products
curl -X GET "http://localhost:8000/products/my-products/" \
  -H "Authorization: Bearer YOUR_TOKEN"
```

## Future Enhancements

1. **Database Migration**: Add Alembic for database migrations
2. **Caching**: Implement Redis caching
3. **Logging**: Add structured logging
4. **Testing**: Add unit and integration tests
5. **Docker**: Add Docker configuration
6. **Environment Configuration**: Add environment-based configuration
7. **Rate Limiting**: Add API rate limiting
8. **Validation**: Add more business rule validations
9. **Pagination**: Enhance pagination with metadata
10. **Role-Based Access Control**: Add user roles and permissions
11. **Password Reset**: Add password reset functionality
12. **Email Verification**: Add email verification for new users
13. **Refresh Tokens**: Add refresh token mechanism
14. **API Versioning**: Add API versioning support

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
