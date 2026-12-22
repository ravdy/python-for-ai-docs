class Client:
    def ping(self):
        return "ready"

client = Client()
print(client.ping())
