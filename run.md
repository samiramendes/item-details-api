# How to Run the Product Item API

This guide explains how to set up, run, and test the Product Item API.

## Prerequisites

- Python 3.8 or higher
- pip (Python package installer)

## Quick Setup

### 1. Clone and Navigate
```bash
git clone <repository-url>
cd item-details-api
```

### 2. Setup Environment
```bash
# Easy way: Use the activation script
./activate.sh

# Manual way:
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install --upgrade pip
pip install -r requirements.txt
```

### 3. Run the API
```bash
# Start the server
python run.py

# The API will be available at: http://localhost:8000
```

## API Documentation

Once running, explore the interactive documentation:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## Database Management

### Populate with Sample Data
```bash
python db_utils/populate_db.py
```

### Clear Database
```bash
python db_utils/clear_db.py
```

## Testing

### Run All Tests

1. **Start the API server** (keep this running):
```bash
python run.py
```

2. **In a new terminal, run tests**:
```bash
python tests/test_api.py
```


## Development Mode

For development with auto-reload:
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

## Stopping the Server

- Press `Ctrl+C` in the terminal where the server is running
- If that doesn't work, find and kill the process:
```bash
lsof -i :8000
kill <PID>
```
## Need Help?

- Check the main README.md for detailed API documentation
- Review AI_HELPER.md for technical details
- Use the interactive docs at http://localhost:8000/docs