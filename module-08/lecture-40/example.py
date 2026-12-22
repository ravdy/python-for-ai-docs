from api import request
payload = {"question": "Status?"}
print(request("POST", "/analyze", payload))
