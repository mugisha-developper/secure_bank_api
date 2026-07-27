# ============================================
# STUDENT: [Your Name]
# COURSE: Software Verification & Validation
# LAB: Authentication API Testing
# ============================================
import time 
import requests

BASE_URL = "http://127.0.0.1:8000"

# ============================================
# TEST 1: Valid Login
# ============================================
def test_valid_login():
    """Test 1: Valid login with correct credentials"""
    payload = {
        "username": "admin",
        "password": "secure123"
    }
    response = requests.post(f"{BASE_URL}/auth/login", json=payload)
    
    assert response.status_code == 200
    assert response.json()["message"] == "Login successful"
    assert response.json()["role"] == "Admin"
    print("✅ Test 1 Passed: Valid login")

# ============================================
# TEST 2: Wrong Password
# ============================================
def test_wrong_password():
    """Test 2: Login with wrong password should return 401"""
    payload = {
        "username": "admin",
        "password": "wrongpassword"
    }
    response = requests.post(f"{BASE_URL}/auth/login", json=payload)
    
    assert response.status_code == 401
    assert response.json()["error"] == "Invalid credentials"
    print("✅ Test 2 Passed: Wrong password")

# ============================================
# TEST 3: Non-Existent User
# ============================================
def test_nonexistent_user():
    """Test 3: Login with non-existent user should return 401"""
    payload = {
        "username": "fakeuser",
        "password": "password123"
    }
    response = requests.post(f"{BASE_URL}/auth/login", json=payload)
    
    assert response.status_code == 401
    assert response.json()["error"] == "Invalid credentials"
    print("✅ Test 3 Passed: Non-existent user")

# ============================================
# TEST 4: Missing Username
# ============================================
def test_missing_username():
    """Test 4: Login with missing username should return 400"""
    payload = {
        "password": "secure123"
    }
    response = requests.post(f"{BASE_URL}/auth/login", json=payload)
    
    assert response.status_code == 400
    assert response.json()["error"] == "Missing username or password"
    print("✅ Test 4 Passed: Missing username")

# ============================================
# TEST 5: Missing Password
# ============================================
def test_missing_password():
    """Test 5: Login with missing password should return 400"""
    payload = {
        "username": "admin"
    }
    response = requests.post(f"{BASE_URL}/auth/login", json=payload)
    
    assert response.status_code == 400
    assert response.json()["error"] == "Missing username or password"
    print("✅ Test 5 Passed: Missing password")

# ============================================
# TEST 6: Register New User
# ============================================
 # Make sure this is at the top of your file!

def test_register_user():
    """Test 6: Register a new user should return 201"""
    # This creates a unique username every time
    timestamp = int(time.time())
    payload = {
        "username": f"user_{timestamp}",
        "password": "newpass123"
    }
    response = requests.post(f"{BASE_URL}/auth/register", json=payload)
    
    assert response.status_code == 201
    assert response.json()["message"] == "User registered successfully"
    print(f"✅ Registered: {payload['username']}")

# ============================================
# TEST 7: Register Existing User
# ============================================
def test_register_existing_user():
    """Test 7: Register an existing user should return 409 Conflict"""
    payload = {
        "username": "admin",
        "password": "newpass"
    }
    response = requests.post(f"{BASE_URL}/auth/register", json=payload)
    
    assert response.status_code == 409
    assert response.json()["error"] == "Username already exists"
    print("✅ Test 7 Passed: Register existing user")

# ============================================
# TEST 8: Register Missing Fields
# ============================================
def test_register_missing_fields():
    """Test 8: Register with missing fields should return 400"""
    payload = {
        "username": "user"
    }
    response = requests.post(f"{BASE_URL}/auth/register", json=payload)
    
    assert response.status_code == 400
    assert response.json()["error"] == "Missing username or password"
    print("✅ Test 8 Passed: Register missing fields")