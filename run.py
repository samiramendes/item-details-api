#!/usr/bin/env python3
"""
Startup script for the ProductItem API
"""

import uvicorn
from app.main import app

if __name__ == "__main__":
    print("🚀 Starting ProductItem API...")
    print("📚 API Documentation: http://localhost:8000/docs")
    print("🔍 ReDoc Documentation: http://localhost:8000/redoc")
    print("🛑 Press Ctrl+C to stop the server")
    print("-" * 50)
    
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,  # Enable auto-reload for development
        log_level="info"
    )
