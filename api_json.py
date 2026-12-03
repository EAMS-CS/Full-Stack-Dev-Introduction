import json

tasks = [
    {"id": 1, "title": "Read the slides", "done": False},
]

def handle_request(method, path, body=None):
    """Return a status code and JSON response for a small tasks API."""
    parts = path.strip("/").split("/")
    if len(parts) not in (1, 2) or parts[0] != "tasks":
        return 404, json.dumps({"error": "Not found"})

    task_id = None
    if len(parts) == 2:
        try:
            task_id = int(parts[1])
        except ValueError:
            return 404, json.dumps({"error": "Not found"})

    if method == "GET" and task_id is None:
        return 200, json.dumps(tasks)

    if method == "POST" and task_id is None:
        try:
            data = json.loads(body or "")
        except json.JSONDecodeError:
            return 400, json.dumps({"error": "Body must be valid JSON"})
        if not isinstance(data, dict) or not isinstance(data.get("title"), str):
            return 400, json.dumps({"error": "Provide a task title"})

        title = data["title"].strip()
        if not title:
            return 400, json.dumps({"error": "Task title cannot be empty"})

        task = {"id": max((item["id"] for item in tasks), default=0) + 1,
                "title": title, "done": False}
        tasks.append(task)
        return 201, json.dumps(task)

    task = next((item for item in tasks if item["id"] == task_id), None)
    if task is None:
        return 404, json.dumps({"error": "Task not found"})

    if method == "GET":
        return 200, json.dumps(task)

    if method == "PUT":
        try:
            data = json.loads(body or "")
        except json.JSONDecodeError:
            return 400, json.dumps({"error": "Body must be valid JSON"})
        if not isinstance(data, dict):
            return 400, json.dumps({"error": "Body must be a JSON object"})
        if "title" in data:
            if not isinstance(data["title"], str) or not data["title"].strip():
                return 400, json.dumps({"error": "Task title cannot be empty"})
            task["title"] = data["title"].strip()
        if "done" in data:
            if not isinstance(data["done"], bool):
                return 400, json.dumps({"error": "done must be true or false"})
            task["done"] = data["done"]
        return 200, json.dumps(task)

    if method == "DELETE":
        tasks.remove(task)
        return 200, json.dumps({"deleted": task_id})

    return 405, json.dumps({"error": "Method not allowed"})

if __name__ == "__main__":
    status, response = handle_request("GET", "/tasks")
    print(f"GET /tasks -> {status}: {response}")

    request_body = json.dumps({"title": "Practice a feature branch"})
    status, response = handle_request("POST", "/tasks", request_body)
    print(f"POST /tasks -> {status}: {response}")
