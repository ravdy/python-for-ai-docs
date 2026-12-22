class Client:
    def ping(self):
        return "ready"

client = Client()
print(type(client).__name__)
