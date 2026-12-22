def classify(cpu):
    if cpu >= 90:
        return "Critical"
    return "Warning" if cpu >= 80 else "Healthy"
