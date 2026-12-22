for name, cpu, memory in [("web", 65, 70), ("api", 85, 72), ("db", 95, 91)]:
    peak = max(cpu, memory)
    if peak >= 90:
        label = "Critical"
    elif peak >= 80:
        label = "Warning"
    else:
        label = "Healthy"
    print(name, cpu, memory, label)
