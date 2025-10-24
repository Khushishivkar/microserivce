from flask import Flask, jsonify

app = Flask(__name__)

# In-memory user data
users = {
    1: {"id": 1, "name": "Khushi", "email": "khushi@example.com"},
    2: {"id": 2, "name": "Karishma", "email": "karishma@example.com"}
}

# Route: Get all users
@app.route("/users")
def get_users():
    return jsonify(list(users.values()))

# Route: Get single user by ID
@app.route("/users/<int:user_id>")
def get_user(user_id):
    return jsonify(users.get(user_id, {"error": "User not found"}))

if __name__ == "__main__":
    # Bind explicitly to localhost (127.0.0.1) to avoid connection issues
    app.run(host="127.0.0.1", port=5000)
