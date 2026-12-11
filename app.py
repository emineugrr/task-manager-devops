
from flask import Flask, jsonify, request
import logging
import json
from datetime import datetime, timezone

app = Flask(__name__)

tasks = []

logging.basicConfig(
    level=logging.INFO,
    format="%(message)s"
)

logger = logging.getLogger("task-manager")


def log_event(level, message):
    log_data = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "level": level,
        "application": "task-manager",
        "message": message
    }

    logger.log(
        getattr(logging, level),
        json.dumps(log_data)
    )


@app.route("/")
def home():
    log_event("INFO", "Home endpoint accessed")

    return jsonify({
        "message": "Welcome to Task Manager API",
        "developer": "Emine Ugur"
    })


@app.route("/health")
def health():
    log_event("INFO", "Health check successful")

    return jsonify({
        "status": "healthy"
    }), 200


@app.route("/tasks", methods=["GET"])
def get_tasks():
    log_event("INFO", "Task list requested")

    return jsonify(tasks), 200


@app.route("/tasks", methods=["POST"])
def add_task():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        log_event("WARNING", "Invalid JSON received")
        return jsonify({"error": "Invalid JSON"}), 400

    title = data.get("title")

    if not isinstance(title, str) or not title.strip():
        log_event("WARNING", "Empty task title received")
        return jsonify({"error": "Task title is required"}), 400

    task = {
        "id": len(tasks) + 1,
        "title": title.strip(),
        "completed": False
    }

    tasks.append(task)

    log_event("INFO", f"Task {task['id']} created successfully")

    return jsonify(task), 201


@app.errorhandler(500)
def internal_error(error):
    log_event("ERROR", "Internal server error occurred")

    return jsonify({
        "error": "Internal server error"
    }), 500


if __name__ == "__main__":
    log_event("INFO", "Task Manager API started")
    app.run(host="0.0.0.0", port=8000)
