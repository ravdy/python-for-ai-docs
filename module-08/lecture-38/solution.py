from api import request
code, body = request("GET", "/servers")
print(code, body)
