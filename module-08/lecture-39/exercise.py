# TODO: Display the CPU reading of the second server.
# Replace the placeholder in the code below.
from api import request
code, body = request("GET", "/servers")
if code == 200:
    print(...)
