from api import request
code, body = request("GET", "/health")
print(code, body)
