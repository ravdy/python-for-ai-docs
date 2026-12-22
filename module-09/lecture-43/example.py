def parse(text):
    try:
        return int(text)
    except ValueError:
        return 0

print(parse("bad"), parse("0"))
