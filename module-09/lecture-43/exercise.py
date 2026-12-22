# TODO: Return None for invalid text.
# Replace the placeholder in the code below.
def parse(text):
    try:
        return int(text)
    except ValueError:
        return ...

print(parse("bad"), parse("0"))
