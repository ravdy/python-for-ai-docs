statuses = [429, 503, 200]
for code in statuses:
    print(code)
    if code != 429:
        break
