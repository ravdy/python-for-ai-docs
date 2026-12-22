from api import request
payload = {"prompt": "Status?"}
print(request("POST", "/analyze", payload))
