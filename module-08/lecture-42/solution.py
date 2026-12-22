statuses = [429, 503, 200]
for code in statuses:
    print(code)
    if code not in (429, 503):
        break
