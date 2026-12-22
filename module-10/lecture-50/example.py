from ops import DemoClient
client = DemoClient()
reply = client.ask("timeout")
print(reply.text)
