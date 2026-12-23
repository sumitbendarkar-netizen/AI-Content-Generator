# AI Content Generator

A Streamlit application that creates blog posts and social media captions using the OpenAI API.

## Features
- Blog Post and Social Media Caption generation
- Seven writing tones and optional instructions
- Regenerate and refine content
- Word and character counts
- Session history and text download
- API key kept outside source code
- Automated pytest suite

## Requirements
Python 3.10 or newer and an OpenAI API key.

## Installation (Windows PowerShell)
```powershell
cd AI_Content_Generator
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
Copy-Item .env.example .env
notepad .env
```
Put your key after `OPENAI_API_KEY=` in `.env`, save, and close Notepad. Do not share or commit `.env`.

## Run
```powershell
streamlit run app.py
```
Open the local URL printed in the terminal (normally http://localhost:8501).

## Test
```powershell
python -m pytest -q
```

## Notes
Live generation requires a valid API key and internet access. Automated tests use mocked API responses and do not consume API credits. Sample outputs are illustrative offline examples, not claims of live API calls.
