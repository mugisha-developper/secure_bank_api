# app_auth.py
from flask import Flask, jsonify, request

app = Flask(__name__)

# User database
USERS = {
    "admin": {"username": "admin", "password": "secure123", "role": "Admin"},
    "user1": {"username": "user1", "password": "pass456", "role": "User"}
}

@app.route("/auth/login", methods=["POST"])
def login():
    data = request.get_json() or {}
    username = data.get("username")
    password = data.get("password")
    
    if not username or not password:
        return jsonify({"error": "Missing username or password"}), 400
    
    user = USERS.get(username)
    if not user or user["password"] != password:
        return jsonify({"error": "Invalid credentials"}), 401
    
    return jsonify({"message": "Login successful", "role": user["role"]}), 200

@app.route("/auth/register", methods=["POST"])
def register():
    data = request.get_json() or {}
    username = data.get("username")
    password = data.get("password")
    
    if not username or not password:
        return jsonify({"error": "Missing username or password"}), 400
    
    if username in USERS:
        return jsonify({"error": "Username already exists"}), 409
    
    USERS[username] = {"username": username, "password": password, "role": "User"}
    return jsonify({"message": "User registered successfully"}), 201

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8000)