# TODO: Configure the monitor with a limit of 80.
# Replace the placeholder in the code below.
class Monitor:
    def __init__(self, limit):
        self.limit = limit

    def alert(self, cpu):
        return cpu >= self.limit

monitor = Monitor(...)
print(monitor.alert(85))
