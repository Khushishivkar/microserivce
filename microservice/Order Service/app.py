from flask import Flask, jsonify

app = Flask(__name__)

# In-memory order data
orders = {
    101: {"orderId": 101, "userId": 1, "product": "Laptop"},
    102: {"orderId": 102, "userId": 2, "product": "Phone"}
}

# Route: Get all orders
@app.route("/orders")
def get_orders():
    return jsonify(list(orders.values()))

# Route: Get single order by ID
@app.route("/orders/<int:order_id>")
def get_order(order_id):
    return jsonify(orders.get(order_id, {"error": "Order not found"}))

if __name__ == "__main__":
    # Bind explicitly to localhost (127.0.0.1)
    app.run(host="127.0.0.1", port=5001)
