def request(method, path, data=None):
    if method == "GET" and path == "/health":
        return 200, {"ready": True}
    if method == "GET" and path == "/servers":
        return 200, {"items": [{"name": "api", "cpu": 85}, {"name": "db", "cpu": 95}]}
    if method == "POST" and path == "/analyze":
        if isinstance(data, dict) and data.get("prompt"):
            return 200, {"received": data["prompt"]}
        return 400, {"error": "prompt required"}
    return 404, {"error": "missing"}
