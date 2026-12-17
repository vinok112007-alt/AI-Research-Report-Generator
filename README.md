# CrewAI Research & Report Generator (Groq)

This beginner project uses two CrewAI agents:
1. **Research Analyst** — prepares a structured research brief.
2. **Professional Report Writer** — turns that brief into a Markdown report.

The crew runs sequentially. The writing task uses the research task as context,
checks the report with a function-based guardrail, and prints a completion
callback. The final report is saved to `reports/final_report.md`.

> Important: This starter version does not use a live web-search tool.
> The model may produce outdated or inaccurate information. Verify important
> facts independently before using the report.

## 1. Requirements

- Windows 10/11
- Python 3.10 to 3.13
- VS Code (recommended)
- A Groq API key: https://console.groq.com/keys

## 2. Open the project

1. Extract the ZIP file.
2. Open the extracted `CrewAI-Groq-Research-Project` folder in VS Code.
3. Open **Terminal → New Terminal**.

## 3. Create and activate a virtual environment

```bash
python -m venv venv
venv\\Scripts\\activate
```

If PowerShell blocks activation, use Command Prompt in VS Code, or run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\\venv\\Scripts\\Activate.ps1
```

## 4. Install packages

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

## 5. Add your Groq API key

1. In VS Code Explorer, make a copy of `.env.example`.
2. Rename the copy to `.env` (the filename must be exactly `.env`).
3. Open `.env` and replace the placeholder with your actual key:

```env
GROQ_API_KEY=your_actual_groq_api_key
```

Never share this key or upload `.env` to GitHub. The `.gitignore` file excludes it.

Get a key from: https://console.groq.com/keys

API access has separate provider limits and terms. A ChatGPT subscription does not
include Groq API usage.

## 6. Run the project

```bash
python main.py
```

When prompted, enter a topic, for example:

```text
Artificial Intelligence in Healthcare
```

The generated report will be saved at:

```text
reports/final_report.md
```

## 7. What you will learn

- `Agent`: defines an AI worker's role, goal, and backstory.
- `Task`: describes the work an agent must complete.
- `context`: passes the research task's result to the writing task.
- `Process.sequential`: runs tasks in order.
- `guardrail`: checks the generated report and can request a retry.
- `callback`: runs a function when a task completes.
- `output_file`: saves the report to a Markdown file.

## Troubleshooting

### `requirements.txt` not found
Make sure the VS Code terminal is open in the extracted project folder. Run `dir`
and check that `requirements.txt` appears in the listing.

### `GROQ_API_KEY is missing`
Check that `.env` is in the same folder as `main.py`, and that the variable is
written as `GROQ_API_KEY=...` without extra quotes or spaces around `=`.

### Authentication or model error
Check that the API key is valid, that your Groq account can access the selected
model, and that the model identifier is currently supported by Groq. Provider
model availability can change.

### Package installation error
Activate the virtual environment first, then run:

```bash
python -m pip install -r requirements.txt
```
