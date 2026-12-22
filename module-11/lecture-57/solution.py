from ops import documents, vector
index = {name: vector(body) for name, body in documents().items()}
print(index["image.md"])
