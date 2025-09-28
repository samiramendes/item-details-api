"""
Database seeding data for the ProductItem API
This file contains sample data to populate the database
"""

from decimal import Decimal
from typing import List, Dict, Any

# Sample users for seeding
SAMPLE_USERS: List[Dict[str, Any]] = [
    {
        "name": "Tech Vendor Inc",
        "email": "vendor1@techvendor.com",
        "password": "TechVendor123"
    },
    {
        "name": "Electronics Plus",
        "email": "vendor2@electronicsplus.com", 
        "password": "Electronics123"
    }
]

# Sample product items for seeding
SAMPLE_PRODUCTS: List[Dict[str, Any]] = [
    # Tech Vendor Inc products (first 8 products)
    {
        "name": "MacBook Pro 16-inch",
        "description": "Apple MacBook Pro with M2 Pro chip, 16GB RAM, 512GB SSD",
        "price": Decimal("2499.99"),
        "available_quantity": 15,
        "vendor_email": "vendor1@techvendor.com",
        "image_url": "https://example.com/images/macbook-pro-16.jpg",
        "rating": 4.8,
        "specifications": {
            "processor": "M2 Pro chip",
            "memory": "16GB unified memory",
            "storage": "512GB SSD",
            "display": "16.2-inch Liquid Retina XDR",
            "weight": "2.15 kg"
        }
    },
    {
        "name": "iPhone 15 Pro",
        "description": "Apple iPhone 15 Pro with A17 Pro chip, 128GB storage",
        "price": Decimal("999.99"),
        "available_quantity": 50,
        "vendor_email": "vendor1@techvendor.com",
        "image_url": "https://example.com/images/iphone-15-pro.jpg",
        "rating": 4.9,
        "specifications": {
            "chip": "A17 Pro",
            "storage": "128GB",
            "display": "6.1-inch Super Retina XDR",
            "camera": "48MP Main, 12MP Ultra Wide, 12MP Telephoto",
            "colors": ["Natural Titanium", "Blue Titanium", "White Titanium", "Black Titanium"]
        }
    },
    {
        "name": "Samsung Galaxy S24 Ultra",
        "description": "Samsung Galaxy S24 Ultra with S Pen, 256GB storage",
        "price": Decimal("1199.99"),
        "available_quantity": 30,
        "vendor_email": "vendor1@techvendor.com"
    },
    {
        "name": "Dell XPS 13",
        "description": "Dell XPS 13 laptop with Intel i7, 16GB RAM, 512GB SSD",
        "price": Decimal("1299.99"),
        "available_quantity": 25,
        "vendor_email": "vendor1@techvendor.com"
    },
    {
        "name": "Sony WH-1000XM5",
        "description": "Sony WH-1000XM5 wireless noise-canceling headphones",
        "price": Decimal("399.99"),
        "available_quantity": 40,
        "vendor_email": "vendor1@techvendor.com"
    },
    {
        "name": "iPad Air",
        "description": "Apple iPad Air with M1 chip, 64GB storage, Wi-Fi",
        "price": Decimal("599.99"),
        "available_quantity": 35,
        "vendor_email": "vendor1@techvendor.com"
    },
    {
        "name": "Microsoft Surface Pro 9",
        "description": "Microsoft Surface Pro 9 with Intel i5, 8GB RAM, 256GB SSD",
        "price": Decimal("1099.99"),
        "available_quantity": 20,
        "vendor_email": "vendor1@techvendor.com"
    },
    {
        "name": "AirPods Pro",
        "description": "Apple AirPods Pro with Active Noise Cancellation",
        "price": Decimal("249.99"),
        "available_quantity": 60,
        "vendor_email": "vendor1@techvendor.com"
    },
    # Electronics Plus products (remaining 7 products)
    {
        "name": "Nintendo Switch OLED",
        "description": "Nintendo Switch OLED model with 64GB storage",
        "price": Decimal("349.99"),
        "available_quantity": 45,
        "vendor_email": "vendor2@electronicsplus.com",
        "image_url": "https://example.com/images/nintendo-switch-oled.jpg",
        "rating": 4.7,
        "specifications": {
            "storage": "64GB internal",
            "display": "7-inch OLED screen",
            "battery": "4.5-9 hours",
            "connectivity": "Wi-Fi, Bluetooth 4.1",
            "games": "Nintendo Switch game library compatible"
        }
    },
    {
        "name": "Samsung 4K Monitor",
        "description": "Samsung 28-inch 4K UHD monitor with USB-C",
        "price": Decimal("299.99"),
        "available_quantity": 18,
        "vendor_email": "vendor2@electronicsplus.com"
    },
    {
        "name": "Logitech MX Master 3S",
        "description": "Logitech MX Master 3S wireless mouse for productivity",
        "price": Decimal("99.99"),
        "available_quantity": 75,
        "vendor_email": "vendor2@electronicsplus.com"
    },
    {
        "name": "Apple Watch Series 9",
        "description": "Apple Watch Series 9 GPS, 45mm, Aluminum case",
        "price": Decimal("429.99"),
        "available_quantity": 55,
        "vendor_email": "vendor2@electronicsplus.com"
    },
    {
        "name": "Canon EOS R6 Mark II",
        "description": "Canon EOS R6 Mark II mirrorless camera body",
        "price": Decimal("2499.99"),
        "available_quantity": 8,
        "vendor_email": "vendor2@electronicsplus.com"
    },
    {
        "name": "Bose QuietComfort 45",
        "description": "Bose QuietComfort 45 wireless noise-canceling headphones",
        "price": Decimal("329.99"),
        "available_quantity": 32,
        "vendor_email": "vendor2@electronicsplus.com"
    },
    {
        "name": "Steam Deck",
        "description": "Valve Steam Deck 64GB handheld gaming device",
        "price": Decimal("399.99"),
        "available_quantity": 12,
        "vendor_email": "vendor2@electronicsplus.com"
    }
]