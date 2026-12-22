"""Opt-in hosted labs. Only the built-in synthetic prompts are intended for use."""
from dotenv import load_dotenv
from openai import OpenAI
from pydantic import BaseModel
from ops import dispatch, ROOT
import argparse
import json
import os

parser = argparse.ArgumentParser()
parser.add_argument("mode", choices=["prompt", "chat", "report", "rag", "tool"])
mode = parser.parse_args().mode
load_dotenv(ROOT / ".env")
model = os.getenv("OPENAI_MODEL")
if not model or not os.getenv("OPENAI_API_KEY"):
    raise SystemExit("Configure projects/.env first.")


class Analysis(BaseModel):
    observation: str
    next_check: str


client = OpenAI(timeout=30, max_retries=0)


def ask(messages, **options):
    return client.chat.completions.create(
        model=model, messages=messages, max_completion_tokens=800, **options
    ).choices[0].message


messages = [{"role": "system", "content": "Use only supplied evidence. State uncertainty. Never run commands."}]
if mode == "tool":
    messages.append({"role": "user", "content": "Check CPU for db using health."})
    tool = {"type": "function", "function": {
        "name": "health", "description": "Read simulated CPU for a lab server",
        "parameters": {"type": "object", "properties": {
            "host": {"type": "string", "enum": ["api", "db"]}},
            "required": ["host"], "additionalProperties": False}}}
    reply = ask(messages, tools=[tool], parallel_tool_calls=False)
    if len(reply.tool_calls or []) != 1:
        raise SystemExit("Expected a single tool proposal. No action taken.")
    call = reply.tool_calls[0]
    observation = dispatch({"name": call.function.name,
                            "arguments": json.loads(call.function.arguments)})
    print("Observed:", observation)
    messages.extend([reply, {"role": "tool", "tool_call_id": call.id,
                              "content": json.dumps(observation)}])
    print(ask(messages).content)
elif mode == "report":
    messages.append({"role": "user", "content": "ERROR timeout. Return a JSON object with observation and next_check strings."})
    answer = ask(messages, response_format={"type": "json_object"})
    print(Analysis.model_validate_json(answer.content).model_dump())
elif mode == "rag":
    from search import search
    source, passage = search("What should I inspect for a full disk?")
    print("Source:", source, passage)
    messages.append({"role": "user", "content": "Full disk. Answer only from this passage or say unknown: " + passage})
    print(ask(messages).content)
else:
    turns = ["Explain this event briefly: checkout ERROR timeout."]
    if mode == "chat":
        turns.append("What service did I mention?")
    for prompt in turns:
        messages.append({"role": "user", "content": prompt})
        text = ask(messages).content
        if not text:
            raise SystemExit("No text. Check model capabilities and token budget.")
        print(text)
        messages.append({"role": "assistant", "content": text})
