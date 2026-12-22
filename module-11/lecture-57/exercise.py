# TODO: Retrieve the stored vector for image.md.
# Replace the placeholder in the code below.
from ops import documents, vector
index = {name: vector(body) for name, body in documents().items()}
print(...)
