from flask import Flask, jsonify, render_template
from prometheus_flask_exporter import PrometheusMetrics
import os
import json
import urllib.request
import urllib.parse

app = Flask(__name__)

metrics = PrometheusMetrics(app)

metrics.info(
    "app_info",
    "DevOps Portfolio Application",
    version=os.getenv("APP_VERSION", "1.0.0")
)

PROMETHEUS_URL = os.getenv(
    "PROMETHEUS_URL",
    "http://prometheus:9090"
)


def prometheus_query(query):
    encoded_query = urllib.parse.urlencode({"query": query})
    url = f"{PROMETHEUS_URL}/api/v1/query?{encoded_query}"

    with urllib.request.urlopen(url, timeout=3) as response:
        data = json.loads(response.read().decode())

    if data.get("status") != "success":
        raise ValueError("Prometheus query failed")

    results = data.get("data", {}).get("result", [])

    if not results:
        return None

    return float(results[0]["value"][1])


@app.get("/")
def home():
    return render_template("index.html")


@app.get("/health")
def health():
    return jsonify({"status": "healthy"}), 200


@app.get("/api/monitoring")
def monitoring():
    try:
        api_up = prometheus_query('up{job="devops-api"}')
        request_rate = prometheus_query(
            'sum(rate(flask_http_request_total[5m]))'
        )
        memory_bytes = prometheus_query(
            'process_resident_memory_bytes'
        )

        return jsonify({
            "application": "healthy",
            "prometheus": "connected",
            "api_status": (
                "up" if api_up == 1
                else "down" if api_up == 0
                else "unknown"
            ),
            "request_rate": request_rate,
            "memory_mb": (
                round(memory_bytes / (1024 * 1024), 2)
                if memory_bytes is not None else None
            )
        }), 200

    except Exception:
        return jsonify({
            "application": "healthy",
            "prometheus": "unavailable",
            "message": "Monitoring data is temporarily unavailable"
        }), 200


@app.get("/test_error")
def test_error():
    return jsonify({
        "status": "error",
        "message": "Intentional test error"
    }), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
