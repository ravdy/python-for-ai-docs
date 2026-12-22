from ops import DemoClient

client = DemoClient()
history = []
while True:
    question = input("Symptom, history or exit > ").strip()
    if question.lower() == "exit":
        break
    if question == "history":
        print(history)
    elif question:
        answer = client.ask(question).text
        print(answer)
        history.append((question, answer))
        history = history[-2:]
