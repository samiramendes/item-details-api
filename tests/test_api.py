#!/usr/bin/env python3
"""
Comprehensive Test Suite for Product Item API
Run this after starting the server with: python run.py

This test suite covers all API routes including:
- Authentication & Authorization
- User Management (Full CRUD)
- Product Item Management (Full CRUD)
- Vendor Association & Ownership
- Error Handling & Edge Cases
"""

import requests
import time
from uuid import UUID

BASE_URL = "http://localhost:8000"


class ComprehensiveAPITester:
    """Comprehensive API test suite with detailed coverage"""
    
    def __init__(self):
        self.access_token = None
        self.user_id = None
        self.second_user_id = None
        self.product_ids = []
        self.test_results = []
        self.timestamp = int(time.time())  # Unique timestamp for test data
    
    def log_test(self, test_name, status, details=""):
        """Log test results with detailed information"""
        result = {
            "test": test_name,
            "status": status,
            "details": details
        }
        self.test_results.append(result)
        status_icon = "✅" if status == "PASS" else "❌" if status == "FAIL" else "⚠️"
        print(f"{status_icon} {test_name}: {status}")
        if details:
            print(f"   Details: {details}")
    
    def get_headers(self):
        """Get headers with authentication if available"""
        if self.access_token:
            return {"Authorization": f"Bearer {self.access_token}"}
        return {}
    
    def make_request(self, method, endpoint, **kwargs):
        """Make HTTP request with error handling"""
        url = f"{BASE_URL}{endpoint}"
        
        # Add authentication headers if available
        if 'headers' not in kwargs:
            # No headers provided, use default with auth
            kwargs['headers'] = self.get_headers()
        else:
            # Headers explicitly provided, respect them (don't add auth unless specifically requested)
            pass
        
        try:
            return requests.request(method, url, **kwargs)
        except requests.exceptions.ConnectionError:
            raise Exception("Could not connect to the API server. Make sure the server is running with: python run.py")
        except Exception as e:
            raise Exception(f"Request failed: {str(e)}")

    # ==================== BASIC ENDPOINTS ====================
    
    def test_basic_endpoints(self):
        """Test basic API endpoints"""
        print("\n🏠 Testing Basic Endpoints...")
        
        # Test root endpoint
        try:
            response = self.make_request("GET", "/")
            if response.status_code == 200:
                data = response.json()
                self.log_test("Basic - Root Endpoint", "PASS", f"API: {data.get('message')}")
            else:
                self.log_test("Basic - Root Endpoint", "FAIL", f"Status: {response.status_code}")
        except Exception as e:
            self.log_test("Basic - Root Endpoint", "FAIL", str(e))
        
        # Test health check
        try:
            response = self.make_request("GET", "/health")
            if response.status_code == 200:
                data = response.json()
                self.log_test("Basic - Health Check", "PASS", f"Status: {data.get('status')}")
            else:
                self.log_test("Basic - Health Check", "FAIL", f"Status: {response.status_code}")
        except Exception as e:
            self.log_test("Basic - Health Check", "FAIL", str(e))

    # ==================== AUTHENTICATION ====================
    
    def test_authentication(self):
        """Test comprehensive authentication flow"""
        print("\n🔐 Testing Authentication...")
        
        # Test user registration with unique email
        user_data = {
            "name": "Test User",
            "email": f"test.user.{self.timestamp}@example.com",
            "password": "TestPass123"
        }
        
        try:
            response = self.make_request("POST", "/users/register", json=user_data)
            if response.status_code == 201:
                user = response.json()
                self.user_id = user["id"]
                self.log_test("Auth - User Registration", "PASS", f"Created user: {user['name']}")
            else:
                self.log_test("Auth - User Registration", "FAIL", f"Status: {response.status_code}, Error: {response.text}")
                return False
        except Exception as e:
            self.log_test("Auth - User Registration", "FAIL", str(e))
            return False
        
        # Test user login
        login_data = {
            "email": f"test.user.{self.timestamp}@example.com",
            "password": "TestPass123"
        }
        
        try:
            response = self.make_request("POST", "/users/login", json=login_data)
            if response.status_code == 200:
                token_data = response.json()
                self.access_token = token_data["access_token"]
                self.log_test("Auth - User Login", "PASS", f"Token type: {token_data['token_type']}")
            else:
                self.log_test("Auth - User Login", "FAIL", f"Status: {response.status_code}, Error: {response.text}")
                return False
        except Exception as e:
            self.log_test("Auth - User Login", "FAIL", str(e))
            return False
        
        # Test token validation
        try:
            response = self.make_request("GET", "/users/me")
            if response.status_code == 200:
                profile = response.json()
                self.log_test("Auth - Token Validation", "PASS", f"Valid token for user: {profile['name']}")
            else:
                self.log_test("Auth - Token Validation", "FAIL", f"Status: {response.status_code}")
        except Exception as e:
            self.log_test("Auth - Token Validation", "FAIL", str(e))
        
        # Test invalid login
        invalid_login = {
            "email": f"test.user.{self.timestamp}@example.com",
            "password": "WrongPassword"
        }
        
        try:
            response = self.make_request("POST", "/users/login", json=invalid_login)
            if response.status_code == 401:
                self.log_test("Auth - Invalid Login Rejection", "PASS", "Correctly rejected invalid credentials")
            else:
                self.log_test("Auth - Invalid Login Rejection", "FAIL", f"Status: {response.status_code}")
        except Exception as e:
            self.log_test("Auth - Invalid Login Rejection", "FAIL", str(e))
        
        # Test unauthorized access
        try:
            response = self.make_request("GET", "/users/me", headers={})
            if response.status_code == 403:
                self.log_test("Auth - Unauthorized Access Rejection", "PASS", "Correctly rejected unauthorized access")
            else:
                self.log_test("Auth - Unauthorized Access Rejection", "FAIL", f"Status: {response.status_code}")
        except Exception as e:
            self.log_test("Auth - Unauthorized Access Rejection", "FAIL", str(e))
        
        # Test invalid token
        invalid_headers = {"Authorization": "Bearer invalid-token-12345"}
        try:
            response = self.make_request("GET", "/users/me", headers=invalid_headers)
            if response.status_code == 401:
                self.log_test("Auth - Invalid Token Rejection", "PASS", "Correctly rejected invalid token")
            else:
                self.log_test("Auth - Invalid Token Rejection", "FAIL", f"Status: {response.status_code}")
        except Exception as e:
            self.log_test("Auth - Invalid Token Rejection", "FAIL", str(e))
        
        return True

    # ==================== USER MANAGEMENT ====================
    
    def test_user_management(self):
        """Test comprehensive user CRUD operations"""
        print("\n👤 Testing User Management...")
        
        # Test get current user profile
        try:
            response = self.make_request("GET", "/users/me")
            if response.status_code == 200:
                profile = response.json()
                self.log_test("User - Get Current User", "PASS", f"User: {profile['name']} ({profile['email']})")
            else:
                self.log_test("User - Get Current User", "FAIL", f"Status: {response.status_code}")
        except Exception as e:
            self.log_test("User - Get Current User", "FAIL", str(e))
        
        # Test update current user
        update_data = {
            "name": "Updated Test User",
            "email": f"updated.test.{self.timestamp}@example.com"
        }
        
        try:
            response = self.make_request("PUT", "/users/me", json=update_data)
            if response.status_code == 200:
                updated_profile = response.json()
                self.log_test("User - Update Current User", "PASS", f"Updated: {updated_profile['name']}")
            else:
                self.log_test("User - Update Current User", "FAIL", f"Status: {response.status_code}")
        except Exception as e:
            self.log_test("User - Update Current User", "FAIL", str(e))
        
        # Test get all users
        try:
            response = self.make_request("GET", "/users/")
            if response.status_code == 200:
                users = response.json()
                self.log_test("User - Get All Users", "PASS", f"Found {len(users)} users")
            else:
                self.log_test("User - Get All Users", "FAIL", f"Status: {response.status_code}")
        except Exception as e:
            self.log_test("User - Get All Users", "FAIL", str(e))
        
        # Test get user by ID
        try:
            response = self.make_request("GET", f"/users/{self.user_id}")
            if response.status_code == 200:
                user = response.json()
                self.log_test("User - Get User by ID", "PASS", f"User: {user['name']}")
            else:
                self.log_test("User - Get User by ID", "FAIL", f"Status: {response.status_code}")
        except Exception as e:
            self.log_test("User - Get User by ID", "FAIL", str(e))
        
        # Test update user by ID
        update_data = {
            "name": "Updated by ID User",
            "email": f"updated.byid.{self.timestamp}@example.com"
        }
        
        try:
            response = self.make_request("PUT", f"/users/{self.user_id}", json=update_data)
            if response.status_code == 200:
                updated_user = response.json()
                self.log_test("User - Update User by ID", "PASS", f"Updated: {updated_user['name']}")
            else:
                self.log_test("User - Update User by ID", "FAIL", f"Status: {response.status_code}")
        except Exception as e:
            self.log_test("User - Update User by ID", "FAIL", str(e))
        
        # Test search users
        try:
            response = self.make_request("GET", "/users/search/?name=test")
            if response.status_code == 200:
                users = response.json()
                self.log_test("User - Search Users", "PASS", f"Found {len(users)} users matching 'test'")
            else:
                self.log_test("User - Search Users", "FAIL", f"Status: {response.status_code}")
        except Exception as e:
            self.log_test("User - Search Users", "FAIL", str(e))
        
        # Test user pagination
        try:
            response = self.make_request("GET", "/users/?skip=0&limit=1")
            if response.status_code == 200:
                users = response.json()
                self.log_test("User - Pagination", "PASS", f"Retrieved {len(users)} users with limit=1")
            else:
                self.log_test("User - Pagination", "FAIL", f"Status: {response.status_code}")
        except Exception as e:
            self.log_test("User - Pagination", "FAIL", str(e))
        
        # Create second user for testing
        second_user_data = {
            "name": "Second Test User",
            "email": f"second.test.{self.timestamp}@example.com",
            "password": "SecondPass123"
        }
        
        try:
            response = self.make_request("POST", "/users/register", json=second_user_data)
            if response.status_code == 201:
                user = response.json()
                self.second_user_id = user["id"]
                self.log_test("User - Create Second User", "PASS", f"Created: {user['name']}")
            else:
                self.log_test("User - Create Second User", "FAIL", f"Status: {response.status_code}")
        except Exception as e:
            self.log_test("User - Create Second User", "FAIL", str(e))

    # ==================== PRODUCT MANAGEMENT ====================
    
    def test_product_management(self):
        """Test comprehensive product CRUD operations"""
        print("\n📦 Testing Product Management...")
        
        # Test create product (authenticated)
        product_data = {
            "name": "Test Product 1",
            "description": "A comprehensive test product for API testing",
            "price": 29.99,
            "available_quantity": 100
        }
        
        try:
            response = self.make_request("POST", "/products/", json=product_data)
            if response.status_code == 201:
                product = response.json()
                self.product_ids.append(product["id"])
                self.log_test("Product - Create Product (Authenticated)", "PASS", 
                             f"Created: {product['name']} (Vendor: {product['vendor_id']})")
            else:
                self.log_test("Product - Create Product (Authenticated)", "FAIL", 
                             f"Status: {response.status_code}, Error: {response.text}")
        except Exception as e:
            self.log_test("Product - Create Product (Authenticated)", "FAIL", str(e))
        
        # Test create product without authentication
        try:
            response = self.make_request("POST", "/products/", json=product_data, headers={})
            if response.status_code == 403:  # No Authorization header returns 403
                self.log_test("Product - Create Product (Unauthorized)", "PASS", 
                             "Correctly rejected unauthorized creation")
            else:
                self.log_test("Product - Create Product (Unauthorized)", "FAIL", 
                             f"Status: {response.status_code}")
        except Exception as e:
            self.log_test("Product - Create Product (Unauthorized)", "FAIL", str(e))
        
        # Test get all products
        try:
            response = self.make_request("GET", "/products/")
            if response.status_code == 200:
                products = response.json()
                self.log_test("Product - Get All Products", "PASS", f"Found {len(products)} products")
            else:
                self.log_test("Product - Get All Products", "FAIL", f"Status: {response.status_code}")
        except Exception as e:
            self.log_test("Product - Get All Products", "FAIL", str(e))
        
        # Test get product by ID
        if self.product_ids:
            try:
                response = self.make_request("GET", f"/products/{self.product_ids[0]}")
                if response.status_code == 200:
                    product = response.json()
                    self.log_test("Product - Get Product by ID", "PASS", f"Product: {product['name']}")
                else:
                    self.log_test("Product - Get Product by ID", "FAIL", f"Status: {response.status_code}")
            except Exception as e:
                self.log_test("Product - Get Product by ID", "FAIL", str(e))
        
        # Test get my products
        try:
            response = self.make_request("GET", "/products/my-products/")
            if response.status_code == 200:
                products = response.json()
                self.log_test("Product - Get My Products", "PASS", 
                             f"Found {len(products)} products owned by current user")
            else:
                self.log_test("Product - Get My Products", "FAIL", f"Status: {response.status_code}")
        except Exception as e:
            self.log_test("Product - Get My Products", "FAIL", str(e))
        
        # Test search products by name
        try:
            response = self.make_request("GET", "/products/search/?name=test")
            if response.status_code == 200:
                products = response.json()
                self.log_test("Product - Search by Name", "PASS", 
                             f"Found {len(products)} products matching 'test'")
            else:
                self.log_test("Product - Search by Name", "FAIL", f"Status: {response.status_code}")
        except Exception as e:
            self.log_test("Product - Search by Name", "FAIL", str(e))
        
        # Test search products with price filter
        try:
            response = self.make_request("GET", "/products/search/?min_price=10&max_price=50")
            if response.status_code == 200:
                products = response.json()
                self.log_test("Product - Search by Price", "PASS", 
                             f"Found {len(products)} products in price range")
            else:
                self.log_test("Product - Search by Price", "FAIL", f"Status: {response.status_code}")
        except Exception as e:
            self.log_test("Product - Search by Price", "FAIL", str(e))
        
        # Test search products with combined filters
        try:
            response = self.make_request("GET", "/products/search/?name=test&min_price=20&max_price=40")
            if response.status_code == 200:
                products = response.json()
                self.log_test("Product - Search Combined", "PASS", 
                             f"Found {len(products)} products with combined filters")
            else:
                self.log_test("Product - Search Combined", "FAIL", f"Status: {response.status_code}")
        except Exception as e:
            self.log_test("Product - Search Combined", "FAIL", str(e))
        
        # Test product pagination
        try:
            response = self.make_request("GET", "/products/?skip=0&limit=1")
            if response.status_code == 200:
                products = response.json()
                self.log_test("Product - Pagination", "PASS", 
                             f"Retrieved {len(products)} products with limit=1")
            else:
                self.log_test("Product - Pagination", "FAIL", f"Status: {response.status_code}")
        except Exception as e:
            self.log_test("Product - Pagination", "FAIL", str(e))
        
        # Test create multiple products
        products_data = [
            {
                "name": "Test Product 2",
                "description": "Second test product",
                "price": 39.99,
                "available_quantity": 75
            },
            {
                "name": "Test Product 3",
                "description": "Third test product",
                "price": 49.99,
                "available_quantity": 25
            }
        ]
        
        created_count = 0
        for i, product_data in enumerate(products_data, 2):
            try:
                response = self.make_request("POST", "/products/", json=product_data)
                if response.status_code == 201:
                    product = response.json()
                    self.product_ids.append(product["id"])
                    created_count += 1
                else:
                    self.log_test(f"Product - Create Product {i}", "FAIL", 
                                 f"Status: {response.status_code}")
            except Exception as e:
                self.log_test(f"Product - Create Product {i}", "FAIL", str(e))
        
        self.log_test("Product - Create Multiple Products", "PASS" if created_count == 2 else "FAIL",
                     f"Created {created_count}/2 products")

    # ==================== VENDOR OWNERSHIP ====================
    
    def test_vendor_ownership(self):
        """Test vendor ownership and authorization"""
        print("\n🔒 Testing Vendor Ownership & Authorization...")
        
        if not self.product_ids:
            self.log_test("Vendor - Ownership Tests", "SKIP", "No products available for testing")
            return
        
        product_id = self.product_ids[0]
        
        # Test vendor association on creation
        if self.product_ids:
            try:
                response = self.make_request("GET", f"/products/{self.product_ids[0]}")
                if response.status_code == 200:
                    product = response.json()
                    if product.get("vendor_id") == self.user_id:
                        self.log_test("Vendor - Auto Assignment", "PASS", 
                                     f"Vendor ID correctly assigned: {product['vendor_id']}")
                    else:
                        self.log_test("Vendor - Auto Assignment", "FAIL", 
                                     f"Vendor ID not assigned correctly. Expected: {self.user_id}, Got: {product.get('vendor_id')}")
                else:
                    self.log_test("Vendor - Auto Assignment", "FAIL", f"Status: {response.status_code}")
            except Exception as e:
                self.log_test("Vendor - Auto Assignment", "FAIL", str(e))
        
        # Test update product (as owner)
        update_data = {
            "name": "Updated Test Product",
            "description": "Updated by owner",
            "price": 39.99,
            "available_quantity": 150
        }
        
        try:
            response = self.make_request("PUT", f"/products/{product_id}", json=update_data)
            if response.status_code == 200:
                product = response.json()
                self.log_test("Vendor - Update as Owner", "PASS", f"Updated: {product['name']}")
            else:
                self.log_test("Vendor - Update as Owner", "FAIL", f"Status: {response.status_code}")
        except Exception as e:
            self.log_test("Vendor - Update as Owner", "FAIL", str(e))
        
        # Test update product without authentication
        try:
            response = self.make_request("PUT", f"/products/{product_id}", json=update_data, headers={})
            if response.status_code == 403:  # No Authorization header returns 403
                self.log_test("Vendor - Update Unauthorized", "PASS", 
                             "Correctly rejected unauthorized update")
            else:
                self.log_test("Vendor - Update Unauthorized", "FAIL", f"Status: {response.status_code}")
        except Exception as e:
            self.log_test("Vendor - Update Unauthorized", "FAIL", str(e))
        
        # Test my products filtering
        try:
            response = self.make_request("GET", "/products/my-products/")
            if response.status_code == 200:
                products = response.json()
                
                # Check that all products belong to current user
                all_owned = all(product.get("vendor_id") == self.user_id for product in products)
                
                if all_owned:
                    self.log_test("Vendor - My Products Filter", "PASS", 
                                 f"All {len(products)} products belong to current user")
                else:
                    self.log_test("Vendor - My Products Filter", "FAIL", 
                                 "Some products don't belong to current user")
            else:
                self.log_test("Vendor - My Products Filter", "FAIL", f"Status: {response.status_code}")
        except Exception as e:
            self.log_test("Vendor - My Products Filter", "FAIL", str(e))
        
        # Test delete product (as owner)
        try:
            response = self.make_request("DELETE", f"/products/{product_id}")
            if response.status_code == 204:
                self.log_test("Vendor - Delete as Owner", "PASS", "Successfully deleted product")
                self.product_ids.remove(product_id)
            else:
                self.log_test("Vendor - Delete as Owner", "FAIL", f"Status: {response.status_code}")
        except Exception as e:
            self.log_test("Vendor - Delete as Owner", "FAIL", str(e))
        
        # Test delete product without authentication
        if self.product_ids:
            try:
                response = self.make_request("DELETE", f"/products/{self.product_ids[0]}", headers={})
                if response.status_code == 403:  # No Authorization header returns 403
                    self.log_test("Vendor - Delete Unauthorized", "PASS", 
                                 "Correctly rejected unauthorized deletion")
                else:
                    self.log_test("Vendor - Delete Unauthorized", "FAIL", f"Status: {response.status_code}")
            except Exception as e:
                self.log_test("Vendor - Delete Unauthorized", "FAIL", str(e))

    # ==================== EDGE CASES ====================
    
    def test_edge_cases(self):
        """Test edge cases and error scenarios"""
        print("\n⚠️ Testing Edge Cases & Error Handling...")
        
        # Test invalid product data
        invalid_product = {
            "name": "",  # Empty name
            "description": "Test",
            "price": -10,  # Negative price
            "available_quantity": -5  # Negative quantity
        }
        
        try:
            response = self.make_request("POST", "/products/", json=invalid_product)
            if response.status_code == 422:  # FastAPI returns 422 for validation errors
                self.log_test("Edge - Invalid Product Data", "PASS", "Correctly rejected invalid data")
            else:
                self.log_test("Edge - Invalid Product Data", "FAIL", f"Status: {response.status_code}")
        except Exception as e:
            self.log_test("Edge - Invalid Product Data", "FAIL", str(e))
        
        # Test invalid user data
        invalid_user = {
            "name": "",
            "email": "invalid-email",
            "password": ""
        }
        
        try:
            response = self.make_request("POST", "/users/register", json=invalid_user)
            if response.status_code == 422:  # FastAPI returns 422 for validation errors
                self.log_test("Edge - Invalid User Data", "PASS", "Correctly rejected invalid data")
            else:
                self.log_test("Edge - Invalid User Data", "FAIL", f"Status: {response.status_code}")
        except Exception as e:
            self.log_test("Edge - Invalid User Data", "FAIL", str(e))
        
        # Test get non-existent product
        fake_uuid = "123e4567-e89b-12d3-a456-426614174000"
        try:
            response = self.make_request("GET", f"/products/{fake_uuid}")
            if response.status_code == 404:
                self.log_test("Edge - Non-existent Product", "PASS", "Correctly returned 404")
            else:
                self.log_test("Edge - Non-existent Product", "FAIL", f"Status: {response.status_code}")
        except Exception as e:
            self.log_test("Edge - Non-existent Product", "FAIL", str(e))
        
        # Test get non-existent user
        try:
            response = self.make_request("GET", f"/users/{fake_uuid}")
            if response.status_code == 404:
                self.log_test("Edge - Non-existent User", "PASS", "Correctly returned 404")
            else:
                self.log_test("Edge - Non-existent User", "FAIL", f"Status: {response.status_code}")
        except Exception as e:
            self.log_test("Edge - Non-existent User", "FAIL", str(e))
        
        # Test pagination edge cases
        try:
            response = self.make_request("GET", "/products/?skip=-1&limit=10")
            if response.status_code in [200, 400, 422]:  # Either handled or rejected
                status_text = "Handled" if response.status_code == 200 else "Rejected"
                self.log_test("Edge - Negative Skip", "PASS", f"Negative skip {status_text.lower()}")
            else:
                self.log_test("Edge - Negative Skip", "FAIL", f"Status: {response.status_code}")
        except Exception as e:
            self.log_test("Edge - Negative Skip", "FAIL", str(e))
        
        # Test empty search
        try:
            response = self.make_request("GET", "/products/search/?name=")
            if response.status_code == 200:
                products = response.json()
                self.log_test("Edge - Empty Search", "PASS", 
                             f"Empty search returned {len(products)} products")
            else:
                self.log_test("Edge - Empty Search", "FAIL", f"Status: {response.status_code}")
        except Exception as e:
            self.log_test("Edge - Empty Search", "FAIL", str(e))

    # ==================== CLEANUP ====================
    
    def cleanup(self):
        """Clean up test data"""
        print("\n🧹 Cleaning up test data...")
        
        # Delete remaining products
        for product_id in self.product_ids:
            try:
                response = self.make_request("DELETE", f"/products/{product_id}")
                if response.status_code == 204:
                    print(f"   Deleted product: {product_id}")
                else:
                    print(f"   Failed to delete product: {product_id}")
            except Exception as e:
                print(f"   Error deleting product {product_id}: {e}")
        
        # Delete second user if created
        if self.second_user_id:
            try:
                response = self.make_request("DELETE", f"/users/{self.second_user_id}")
                if response.status_code == 204:
                    print(f"   Deleted second user: {self.second_user_id}")
                else:
                    print(f"   Failed to delete second user: {self.second_user_id}")
            except Exception as e:
                print(f"   Error deleting second user {self.second_user_id}: {e}")
        
        # Delete main user
        if self.user_id:
            try:
                response = self.make_request("DELETE", f"/users/{self.user_id}")
                if response.status_code == 204:
                    print(f"   Deleted main user: {self.user_id}")
                else:
                    print(f"   Failed to delete main user: {self.user_id}")
            except Exception as e:
                print(f"   Error deleting main user {self.user_id}: {e}")

    # ==================== SUMMARY ====================
    
    def print_summary(self):
        """Print comprehensive test summary"""
        print("\n" + "="*80)
        print("📊 COMPREHENSIVE TEST SUMMARY")
        print("="*80)
        
        total_tests = len(self.test_results)
        passed_tests = len([r for r in self.test_results if r["status"] == "PASS"])
        failed_tests = len([r for r in self.test_results if r["status"] == "FAIL"])
        skipped_tests = len([r for r in self.test_results if r["status"] == "SKIP"])
        
        print(f"Total Tests: {total_tests}")
        print(f"✅ Passed: {passed_tests}")
        print(f"❌ Failed: {failed_tests}")
        print(f"⚠️ Skipped: {skipped_tests}")
        print(f"Success Rate: {(passed_tests/total_tests)*100:.1f}%" if total_tests > 0 else "N/A")
        
        if failed_tests > 0:
            print("\n❌ Failed Tests:")
            for result in self.test_results:
                if result["status"] == "FAIL":
                    print(f"   - {result['test']}: {result['details']}")
        
        print("\n" + "="*80)

    def run_all_tests(self):
        """Run comprehensive test suite"""
        print("🚀 Starting Comprehensive API Test Suite")
        print("="*80)
        
        try:
            # Run all test categories
            self.test_basic_endpoints()
            
            # Authentication is critical - if it fails, skip dependent tests
            if not self.test_authentication():
                print("\n❌ Authentication failed - skipping dependent tests")
                self.print_summary()
                return
            
            self.test_user_management()
            self.test_product_management()
            self.test_vendor_ownership()
            self.test_edge_cases()
            
            self.print_summary()
            
            # Ask user if they want to cleanup
            try:
                cleanup = input("\n🧹 Do you want to cleanup test data? (y/n): ").lower().strip()
                if cleanup == 'y':
                    self.cleanup()
                else:
                    print("Test data preserved for manual inspection.")
            except EOFError:
                print("\n🧹 Skipping cleanup (non-interactive mode)")
                
        except Exception as e:
            print(f"❌ Critical error during testing: {e}")
            self.print_summary()


def main():
    """Main test function"""
    tester = ComprehensiveAPITester()
    
    try:
        tester.run_all_tests()
    except requests.exceptions.ConnectionError:
        print("❌ Error: Could not connect to the API server.")
        print("   Make sure the server is running with: python run.py")
    except KeyboardInterrupt:
        print("\n\n⚠️ Testing interrupted by user.")
        tester.print_summary()
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        tester.print_summary()


if __name__ == "__main__":
    main()
