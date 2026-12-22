from ops import propose
call = propose("health db")
print(call["arguments"]["host"])
