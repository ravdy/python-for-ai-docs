from ops import dispatch
call = {"name": "health", "arguments": {"host": "api"}}
print(dispatch(call)["cpu"])
