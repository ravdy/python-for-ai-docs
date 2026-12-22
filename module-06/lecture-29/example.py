def healthy(cpu: int) -> bool:
    """Check whether CPU is below 80."""
    return cpu < 80

print(healthy.__doc__)
