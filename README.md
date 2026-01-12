# Pepper

This is Pepper — a small local AI agent that I built to run tool-backed tasks on my machine. It wraps a local language model, a sand-boxed file API, and a few helper tools (open websites, apps, simple file ops). Use Pepper when you want a lightweight, local assistant for automation and scripted workflows.

What Pepper does
- Converts user prompts into structured tool calls.
- Provides file sandboxing inside the `data` folder.
- Lets you open allowed apps and websites from scripts.

When to use it
- Quick local automation: open a website, create/read files inside `data/`.
- Prototyping agent workflows before moving to hosted APIs.

Quick overview of the code
- `agent.py` — main loop and model integration.
- `prompts.py` — system prompt and response format rules.
- `registry.py` — maps tool names to functions.
- `tools.py` — sandboxed file operations and web/app helpers.
- `data/` — sandbox folder where `tools.py` reads/writes files.

Requirements
- Linux (I developed and tested on Linux).
- Python 3.10+ recommended.
- A local model or internet access to download one; dependencies in `requirements.txt`.
- After cloning the repo, create a folder called data 
- `BASE_DIR`: folder that `tools.py` uses for sandboxed file ops (default `data`).


.gitignore suggestion
Add this to `Pepper/.gitignore` to avoid committing large files or sensitive data:

```
data/
*.pt
*.bin
__pycache__/
.env
.vscode/
.DS_Store
```

Install and run (my workflow)
1. Clone the repo and enter the folder:

```bash
git clone https://github.com/Dhayanithi-545/Pepper.git
cd Pepper
```

2. Create a Python virtual environment and install deps:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

3. Create your `Pepper/.env` (see example above) and ensure `data/` is set how you want.

4. Run the agent (interactive):

```bash
python agent.py
```

The program starts a simple REPL. Type requests and the agent will try to return a JSON action that `registry.py` maps to a tool function.

How the sandbox works
- All file operations use `BASE_DIR` inside `tools.py` (default `data`). This prevents tools from touching files outside the sandbox unless you change the code.
- `tools.py` also contains a small whitelist of apps and website shortcuts. Modify `ALLOWED_APPS` and `WEBSITES` only if you know what you're doing.

Troubleshooting
- Model loading errors: check `MODEL_NAME` and whether you have local weights or internet access to download them.
- Missing files in `data/`: ensure the files exist and have correct permissions.
- Brave opens fail: `tools.py` expects `brave-browser` binary; change the browser name or install Brave.

Security reminders
- Never commit `.env` or actual model weights to GitHub.
- Keep `data/` out of git if it will contain large or sensitive files.
