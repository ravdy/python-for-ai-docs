from api import request
code, body = request("GET", "/health")
print(200 <= code < 300)
