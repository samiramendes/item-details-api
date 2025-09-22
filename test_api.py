#!/usr/bin/env python3
"""
Simple test script to verify the API functionality
Run this after starting the server with: python -m app.main
"""

import requests
import json
from decimal import Decimal

BASE_URL = "http://localhost:8000"

def test_api():
    """Test the ProductItem API endpoints"""
    
    print("🚀 Testing ProductItem API...")
    
    # Test 1: Health check
    print("\n1. Testing health check...")
    response = requests.get(f"{BASE_URL}/health")
    print(f"   Status: {response.status_code}")
    print(f"   Response: {response.json()}")
    
    # Test 2: Create a product
    print("\n2. Creating a product...")
    product_data = {
        "name": "Test Laptop",
        "description": "A test laptop for API testing",
        "price": "999.99",
        "available_quantity": 10
    }
    response = requests.post(f"{BASE_URL}/products/", json=product_data)
    print(f"   Status: {response.status_code}")
    if response.status_code == 201:
        product = response.json()
        product_id = product["id"]
        print(f"   Created product with ID: {product_id}")
    else:
        print(f"   Error: {response.text}")
        return
    
    # Test 3: Get the created product
    print(f"\n3. Getting product {product_id}...")
    response = requests.get(f"{BASE_URL}/products/{product_id}")
    print(f"   Status: {response.status_code}")
    if response.status_code == 200:
        print(f"   Product: {response.json()}")
    
    # Test 4: Update the product
    print(f"\n4. Updating product {product_id}...")
    update_data = {
        "name": "Updated Test Laptop",
        "price": "1099.99"
    }
    response = requests.put(f"{BASE_URL}/products/{product_id}", json=update_data)
    print(f"   Status: {response.status_code}")
    if response.status_code == 200:
        print(f"   Updated product: {response.json()}")
    
    # Test 5: Get all products
    print("\n5. Getting all products...")
    response = requests.get(f"{BASE_URL}/products/")
    print(f"   Status: {response.status_code}")
    if response.status_code == 200:
        products = response.json()
        print(f"   Found {len(products)} products")
    
    # Test 6: Search products
    print("\n6. Searching products...")
    response = requests.get(f"{BASE_URL}/products/search/?name=laptop")
    print(f"   Status: {response.status_code}")
    if response.status_code == 200:
        products = response.json()
        print(f"   Found {len(products)} products matching 'laptop'")
    
    # Test 7: Delete the product
    print(f"\n7. Deleting product {product_id}...")
    response = requests.delete(f"{BASE_URL}/products/{product_id}")
    print(f"   Status: {response.status_code}")
    if response.status_code == 204:
        print("   Product deleted successfully")
    
    # Test 8: Verify deletion
    print(f"\n8. Verifying deletion of product {product_id}...")
    response = requests.get(f"{BASE_URL}/products/{product_id}")
    print(f"   Status: {response.status_code}")
    if response.status_code == 404:
        print("   Product not found (deleted successfully)")
    
    print("\n✅ API testing completed!")

if __name__ == "__main__":
    try:
        test_api()
    except requests.exceptions.ConnectionError:
        print("❌ Error: Could not connect to the API server.")
        print("   Make sure the server is running with: python -m app.main")
    except Exception as e:
        print(f"❌ Error: {e}")
