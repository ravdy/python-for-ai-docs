class Monitor:
    def __init__(self, limit):
        self.limit = limit

    def alert(self, cpu):
        return cpu >= self.limit

monitor = Monitor(90)
print(monitor.alert(85))
