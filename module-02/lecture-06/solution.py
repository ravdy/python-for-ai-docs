import importlib.util
name = "json"
print("available" if importlib.util.find_spec(name) else "missing")
