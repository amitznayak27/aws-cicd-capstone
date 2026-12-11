
from flask import Flask, render_template, jsonify

app = Flask(__name__)

APP_VERSION = "1.1"

employees = [
    {"id": 1, "name": "Amit", "department": "IT"},
    {"id": 2, "name": "Rahul", "department": "HR"},
    {"id": 3, "name": "Priya", "department": "Finance"}
]

@app.route("/")
def home():
    return render_template(
        "index.html",
        employees=employees,
        version=APP_VERSION
    )

@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "version": APP_VERSION
    })

@app.route("/employees")
def get_employees():
    return jsonify(employees)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

