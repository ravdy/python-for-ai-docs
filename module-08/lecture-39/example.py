from api import request
code, body = request("GET", "/servers")
if code == 200:
    print(body["items"][0]["name"])
