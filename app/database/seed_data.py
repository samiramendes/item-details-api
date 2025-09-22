"""
Database seeding data for the ProductItem API
This file contains sample data to populate the database
"""

from decimal import Decimal
from typing import List, Dict, Any

# Sample product items for seeding
SAMPLE_PRODUCTS: List[Dict[str, Any]] = [
    {
        "name": "MacBook Pro 16-inch",
        "description": "Apple MacBook Pro with M2 Pro chip, 16GB RAM, 512GB SSD",
        "price": Decimal("2499.99"),
        "available_quantity": 15
    },
    {
        "name": "iPhone 15 Pro",
        "description": "Apple iPhone 15 Pro with A17 Pro chip, 128GB storage",
        "price": Decimal("999.99"),
        "available_quantity": 50
    },
    {
        "name": "Samsung Galaxy S24 Ultra",
        "description": "Samsung Galaxy S24 Ultra with S Pen, 256GB storage",
        "price": Decimal("1199.99"),
        "available_quantity": 30
    },
    {
        "name": "Dell XPS 13",
        "description": "Dell XPS 13 laptop with Intel i7, 16GB RAM, 512GB SSD",
        "price": Decimal("1299.99"),
        "available_quantity": 25
    },
    {
        "name": "Sony WH-1000XM5",
        "description": "Sony WH-1000XM5 wireless noise-canceling headphones",
        "price": Decimal("399.99"),
        "available_quantity": 40
    },
    {
        "name": "iPad Air",
        "description": "Apple iPad Air with M1 chip, 64GB storage, Wi-Fi",
        "price": Decimal("599.99"),
        "available_quantity": 35
    },
    {
        "name": "Microsoft Surface Pro 9",
        "description": "Microsoft Surface Pro 9 with Intel i5, 8GB RAM, 256GB SSD",
        "price": Decimal("1099.99"),
        "available_quantity": 20
    },
    {
        "name": "AirPods Pro",
        "description": "Apple AirPods Pro with Active Noise Cancellation",
        "price": Decimal("249.99"),
        "available_quantity": 60
    },
    {
        "name": "Nintendo Switch OLED",
        "description": "Nintendo Switch OLED model with 64GB storage",
        "price": Decimal("349.99"),
        "available_quantity": 45
    },
    {
        "name": "Samsung 4K Monitor",
        "description": "Samsung 28-inch 4K UHD monitor with USB-C",
        "price": Decimal("299.99"),
        "available_quantity": 18
    },
    {
        "name": "Logitech MX Master 3S",
        "description": "Logitech MX Master 3S wireless mouse for productivity",
        "price": Decimal("99.99"),
        "available_quantity": 75
    },
    {
        "name": "Apple Watch Series 9",
        "description": "Apple Watch Series 9 GPS, 45mm, Aluminum case",
        "price": Decimal("429.99"),
        "available_quantity": 55
    },
    {
        "name": "Canon EOS R6 Mark II",
        "description": "Canon EOS R6 Mark II mirrorless camera body",
        "price": Decimal("2499.99"),
        "available_quantity": 8
    },
    {
        "name": "Bose QuietComfort 45",
        "description": "Bose QuietComfort 45 wireless noise-canceling headphones",
        "price": Decimal("329.99"),
        "available_quantity": 32
    },
    {
        "name": "Steam Deck",
        "description": "Valve Steam Deck 64GB handheld gaming device",
        "price": Decimal("399.99"),
        "available_quantity": 12
    }
]

# Categories for organizing products (for future use)
PRODUCT_CATEGORIES = [
    "Laptops",
    "Smartphones", 
    "Tablets",
    "Audio",
    "Gaming",
    "Monitors",
    "Accessories",
    "Cameras"
]

# Price ranges for testing (for future use)
PRICE_RANGES = {
    "budget": (0, 200),
    "mid_range": (200, 800),
    "premium": (800, 2000),
    "luxury": (2000, 10000)
}
