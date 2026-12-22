# Real library labs

[Course](../README.md) · [Project guide](README.md)

Run from the extracted **course root** with the virtual environment active. The core track is free of third-party packages. These independent extensions need installation access. They have been syntax-checked only. The version ranges are a starting point. Save your working versions using pip freeze.

## 36 and 47 • Block YAML and schema validation

```bash
python -m pip install PyYAML "pydantic>=2,<3"
python projects/packages.py
```

Read [packages.py](packages.py). The YAML service is a mapping containing another mapping. safe_load converts the unquoted port to an integer. The Pydantic schema combines a closed set of severities and a required list of strings. Expect 443, one valid incident and two errors on the second record. Fix the second record by changing Maybe to Low and adding an evidence array. Confirm that both records now validate.

## 37–42 • Real HTTP over loopback

```bash
python -m pip install requests
python projects/http_lab.py
```

[http_lab.py](http_lab.py) opens a temporary local server on a system-selected port. The client sends GET and POST requests and decodes JSON. Compare status codes 200, 200 and 404. Replace the POST field prompt with question and predict 400. Restore prompt. If local sockets are blocked, keep using api.py in the lecture folder.

## 57–59 • Learned embeddings and Chroma

```bash
python -m pip install "chromadb>=1,<2"
python projects/search.py
```

The first run can download embedding model files. [search.py](search.py) treats each short runbook as one passage. The collection embeds documents and queries with its default encoder and stores the index in memory. Compare the returned filename to disk.md. Try a paraphrase, then an unrelated question. A nearest match can still be wrong. Inspect the passage before accepting it. Do not use this tiny index for operational decisions.

## 49–54, 59 and 63 • Hosted OpenAI lab

These commands transmit synthetic examples and can incur API charges. Use a dedicated key with a limited budget. Skip if you have no API access. Only use original practice documents. The RAG command sends a selected passage from your local runbooks.

1. Install with `python -m pip install "openai>=2,<3" python-dotenv "pydantic>=2,<3"`.
2. Create a private file named `projects/.env` using the two lines below. Replace both placeholders with your own settings. Choose an available Chat Completions model supporting JSON mode, function calling and max_completion_tokens. Never put real values in Python or screenshots.
3. Run one command at a time. The chat and tool examples make up to two calls each. The others make one each.

```dotenv
OPENAI_API_KEY=replace_me
OPENAI_MODEL=replace_me
```

| Command | Observe and verify |
|---|---|
| `python projects/live.py prompt` | A timeout is an observation. Reject unsupported claims about the database. |
| `python projects/live.py chat` | The second answer should remember checkout. Remove the first turn from history and compare. |
| `python projects/live.py report` | Check observation and next_check. Rename a required field in the schema and study the validation error. |
| `python projects/live.py rag` | Complete the Chroma setup first. Compare each claim against the printed source. |
| `python projects/live.py tool` | Follow proposal → validation → simulated reading → final explanation. Verify db reports 95 percent. |

Read [live.py](live.py) beside [ops.py](ops.py). The model proposes arguments. Your application alone decides what can run. A rejected call stops the exercise. For 401 check the environment privately. For 429 stop and check limits. For 400 check the selected model supports the requested features. Do not repeatedly retry a billable operation.

## 67 • Browser application

```bash
python -m pip install "streamlit>=1.40,<2"
python -m streamlit run projects/app.py --server.address 127.0.0.1
```

Open the local URL printed by Streamlit. Upload projects/application.log, switch the host to db and download the JSON. Compare against the command-line report. Stop with Ctrl+C. This interface runs the offline engine even if you configured a key.
