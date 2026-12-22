from ops import DemoClient
client = DemoClient()
reply = client.ask("disk")
print(reply.text)
