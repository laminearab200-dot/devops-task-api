from flask import Flask, request, jsonify

app = Flask(__name__)

# Liste en mémoire
tasks = []

@app.route("/tasks", methods=["GET"])
def get_tasks():
    return jsonify(tasks)

@app.route("/tasks", methods=["POST"])
def add_task():
    data = request.get_json()
    task = data.get("task")
    if task:
        tasks.append(task)
        return jsonify({"message": "Task added"}), 201
    return jsonify({"error": "No task provided"}), 400

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
