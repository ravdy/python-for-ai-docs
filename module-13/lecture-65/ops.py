"""Offline teaching engine. Uses no cloud resources or real machine readings."""
from pathlib import Path
from types import SimpleNamespace
import re

ROOT = Path(__file__).resolve().parent
GROUPS = ({"timeout", "network", "connectivity"}, {"volume", "disk", "storage"},
          {"image", "registry", "imagepullbackoff"})
HOSTS = {"api": 85, "db": 95}


def documents():
    return {p.name: p.read_text(encoding="utf-8").strip()
            for p in sorted((ROOT / "runbooks").glob("*.md"))}


def vector(text):
    words = set(re.findall(r"[a-z]+", text.lower()))
    return [int(bool(group & words)) for group in GROUPS]


def retrieve(question):
    query = vector(question)
    matches = []
    for name, body in documents().items():
        score = sum(a * b for a, b in zip(query, vector(body)))
        if score:
            matches.append((score, name, body))
    matches.sort(reverse=True)
    if not matches or (len(matches) > 1 and matches[0][0] == matches[1][0]):
        return "unresolved", "Request more evidence and review manually."
    return matches[0][1:]


class DemoClient:
    name = "offline"

    def ask(self, question):
        return SimpleNamespace(text=retrieve(question)[1])


def propose(question):
    parts = question.lower().split()
    if len(parts) == 2 and parts[0] == "health":
        return {"name": "health", "arguments": {"host": parts[1]}}
    return None


def health(host):
    return {"host": host, "cpu": HOSTS[host]}


def dispatch(call):
    if not isinstance(call, dict) or set(call) != {"name", "arguments"}:
        raise ValueError("Malformed tool call")
    args = call["arguments"]
    if call["name"] != "health" or not isinstance(args, dict) or set(args) != {"host"}:
        raise ValueError("Unsupported call")
    if not isinstance(args["host"], str) or args["host"] not in HOSTS:
        raise ValueError("Unknown host")
    return health(args["host"])


def agent(question):
    try:
        reading = dispatch(propose(question))
    except ValueError:
        return "No authorized tool call."
    return f"{reading['host']} CPU: {reading['cpu']}% (simulated)"


def errors(text):
    return list(dict.fromkeys(line.strip() for line in text.splitlines()
                              if line.strip().startswith("ERROR ")))


def report(text, host="api"):
    evidence = errors(text)
    source, advice = retrieve(" ".join(evidence))
    reading = dispatch({"name": "health", "arguments": {"host": host}})
    result = {"mode": "offline simulation", "evidence": evidence, "source": source,
              "next": advice, "health": reading, "cause": "unconfirmed"}
    if source != "unresolved" and documents().get(source) != advice:
        raise ValueError("Check the source")
    return result
