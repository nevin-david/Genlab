# Genlab Groq Chat

A simple chat app built with [Streamlit](https://streamlit.io/) that talks to a language model hosted on [Groq](https://groq.com/).

## Features

- Chat interface with streaming replies
- Keeps the last 20 messages of conversation as context
- "Clear chat" button in the sidebar

## Requirements

- Python 3.14 or newer
- A Groq API key, from the [Groq console](https://console.groq.com/)
- [uv](https://docs.astral.sh/uv/) (recommended), or pip

## Setup

1. Clone the repository:

   ```bash
   git clone https://github.com/nevin-david/Genlab.git
   cd Genlab
   ```

2. Create a `.env` file in the project folder with your key:

   ```env
   GROQ_API_KEY=your_key_here
   ```

   Never commit this file. It is already listed in `.gitignore`.

3. Install the dependencies:

   ```bash
   uv sync
   ```

## Running the app

```bash
uv run streamlit run main.py
```

Then open the local address Streamlit shows (usually http://localhost:8501).

## Project files

| File | Purpose |
|---|---|
| `main.py` | The Streamlit chat app |
| `pyproject.toml` | Project metadata and dependencies |
| `uv.lock` | Locked dependency versions |
| `requerments.txt` | Dependency list for pip users |
| `.python-version` | Python version used by uv |

## Changing the model

Edit the `MODEL` value near the top of `main.py`.
