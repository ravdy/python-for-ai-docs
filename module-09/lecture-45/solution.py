class Monitor:
    def __init__(self, limit):
        self.limit = limit

    def alert(self, cpu):
        return cpu >= self.limit

monitor = Monitor(80)
print(monitor.alert(85))
