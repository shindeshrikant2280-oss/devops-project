from flask import Flask, jsonify
from prometheus_flask_exporter import PrometheusMetrics
import os

app = Flask(__name__)

metrics = PrometheusMetrics(app)

metrics.info(
    "app_info",
    "DevOps Portfolio Application",
    version=os.getenv("APP_VERSION", "1.0.0")
)

@app.get("/")
def home():
    return jsonify({
        "application": "DevOps Portfolio Platform",
        "status": "running",
        "version": os.getenv("APP_VERSION", "1.0.0")
    })

@app.get("/health")
def health():
    return jsonify({"status": "healthy"}), 200

@app.get("/test_error")
def test_error():
    return jsonify({
        "status": "error",
        "message": "Intentional test error"
    }), 500

if __name__ == "__main__":
   app.run(host="0.0.0.0",port=5000)
