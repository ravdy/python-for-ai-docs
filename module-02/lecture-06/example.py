import importlib.util
name = "json"
print(importlib.util.find_spec(name) is not None)
