# Start here • Prepare your laptop

[Course map](README.md) · [First lab](module-01/lecture-01/README.md)

## 1. Prepare a folder

Extract the ZIP into a directory you can edit. Open the folder containing this file and module-01 in VS Code. Use Terminal → New Terminal. The terminal is where you type commands. Python files contain code. If you see a >>> prompt, enter exit() before typing shell commands.

## 2. Install Python

Use [Python downloads](https://www.python.org/downloads/) or your operating system's package manager. Python 3.12 is the reference interpreter. A compatible later Python can run the core labs. Optional libraries may have different support windows.

- Windows • Install Python with the launcher. Check `py -3.12 --version`. If only python is available, verify its version and use python instead of py -3.12.
- macOS • Install Python 3 from Python.org and check `python3 --version`. If several versions exist try python3.12.
- Ubuntu or Debian • Check `python3 --version`. If missing, install python3, python3-venv and python3-pip with your normal package manager. On managed devices ask your administrator for the approved installation.
- Editor • [VS Code](https://code.visualstudio.com/) and the Microsoft Python extension are recommended. Any plain text editor works.

## 3. Create an isolated workspace once

**Windows PowerShell**

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

If activation is blocked, open Command Prompt in the course folder and run `.venv\Scripts\activate.bat`. You can also call the interpreter directly using `.\.venv\Scripts\python.exe` from the course root.

**macOS or Linux**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Repeat only the activation line when opening a new terminal. In VS Code select the .venv interpreter using Python: Select Interpreter. Run these commands from the root.

```bash
python --version
python -c "import sys; print(sys.executable)"
python module-01/lecture-01/example.py
python projects/checks.py
```

You should see a path containing .venv, then checkout, then 11 checks passed. There is nothing else to install for the core track.

## 4. Run your first exercise

```bash
cd module-01/lecture-01
python example.py
```

Open exercise.py in the editor. Replace the three dots with the expression described in the README. Save, then run these one at a time.

```bash
python exercise.py
python check.py
python solution.py
cd ../..
```

The last command returns to the root. For lecture 2 use cd module-01/lecture-02. If you prefer the file explorer, right-click the lecture folder and open an integrated terminal with the active interpreter. Do not work inside the ZIP preview.

## Troubleshooting

| Symptom | Check |
|---|---|
| Can't open file | List the directory with dir on Windows or ls on macOS/Linux. Confirm example.py is visible. |
| ModuleNotFoundError for ops or api | Restore the complete lecture folder, including supporting files. Do not install a package named ops. |
| SyntaxError | Check the previous line for an open quote, missing bracket or missing colon. |
| IndentationError | Use four spaces per level and avoid mixing tabs with spaces. |
| KeyError | Print the available dictionary keys before indexing. |
| Unexpected Ellipsis or ... | Replace the placeholder in exercise.py and save. |
| Output from an earlier run | Verify your terminal path and the active editor filename. |
| Check fails despite similar output | Remove debug prints and inspect punctuation, capitalization and data types. Restore the original solution and fixtures. |
| Mermaid diagram appears as text | Open the README on GitHub or use a Markdown preview with Mermaid support. |
| Packages unavailable | Stay on the offline track. Install only the packages for your chosen extension later. |

When done, run deactivate. Never upload your .venv or .env files.
