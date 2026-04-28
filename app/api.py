from flask import Flask, request, jsonify
from .calculator import Calculator

app = Flask(__name__)
calc = Calculator()

OPERATIONS = {
    "add": lambda a, b: calc.add(a, b),
    "subtract": lambda a, b: calc.subtract(a, b),
    "multiply": lambda a, b: calc.multiply(a, b),
    "divide": lambda a, b: calc.divide(a, b),
    "power": lambda a, b: calc.power(a, b),
}


@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok"})


@app.route("/calculate", methods=["POST"])
def calculate():
    data = request.get_json()
    if not data:
        return jsonify({"error": "Request body must be JSON"}), 400

    operation = data.get("operation")
    a = data.get("a")
    b = data.get("b")

    if operation not in OPERATIONS:
        return jsonify({"error": f"Unknown operation '{operation}'. Use: {list(OPERATIONS)}"}), 400

    if a is None or b is None:
        return jsonify({"error": "Fields 'a' and 'b' are required"}), 400

    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        return jsonify({"error": "Fields 'a' and 'b' must be numbers"}), 400

    try:
        result = OPERATIONS[operation](a, b)
        return jsonify({"operation": operation, "a": a, "b": b, "result": result})
    except ValueError as e:
        return jsonify({"error": str(e)}), 422


@app.route("/sqrt", methods=["POST"])
def sqrt():
    data = request.get_json()
    if not data:
        return jsonify({"error": "Request body must be JSON"}), 400

    n = data.get("n")
    if n is None:
        return jsonify({"error": "Field 'n' is required"}), 400

    if not isinstance(n, (int, float)):
        return jsonify({"error": "Field 'n' must be a number"}), 400

    try:
        result = calc.sqrt(n)
        return jsonify({"operation": "sqrt", "n": n, "result": result})
    except ValueError as e:
        return jsonify({"error": str(e)}), 422


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
