turns = ["hi", "", "EXIT", "later"]
while turns:
    text = turns.pop(0)
    if not text:
        continue
    if text == "exit":
        break
    print(text)
