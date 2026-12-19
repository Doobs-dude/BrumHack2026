# BrumHack2026

Glok is a small fact-checking prototype with command-line and Tkinter interfaces.

## Setup

Use Python 3.10 or later. Install the dependencies with:

```bash
python -m pip install -r requirements.txt
```

For the Google Gemini scripts (`agent.py`, `glok.py`, and `testing.py`), copy
`.env.example` to `.env` and set `GOOGLE_API_KEY` to a key from Google AI Studio.
The scripts load `.env` locally. Never commit `.env`; revoke any key that has
previously been exposed.

Run an entry point with `python agent.py`, `python glok.py`, `python testing.py`,
or `python the.py`. `the.py` uses Tkinter and contacts an external service; avoid
entering private or sensitive information into it.

The `setup.sh` helper creates a virtual environment and installs the same
dependencies on Bash-compatible systems.