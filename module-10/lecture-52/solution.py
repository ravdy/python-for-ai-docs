history = []
for question in ["Disk?", "CPU?", "Timeout?"]:
    history.append(("user", question))
    history.append(("assistant", "checking"))
print(history[-4:])
