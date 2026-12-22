def alert(cpu, limit=90):
    return cpu >= limit

print(alert(82))
