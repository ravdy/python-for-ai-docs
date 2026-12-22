import os
os.environ["LAB_KEY"] = "demo-only"
key = os.getenv("LAB_KEY")
print(bool(key))
