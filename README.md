# Film Mad Chatbot

A conversational chatbot about films, with memory and knowledge base, delivered via a web app and CLI.

## Overview

This project includes:
- Natural language understanding (NLU) and response generation
- A dialogue manager with user memory
- A Flask-like web interface and a CLI client

## Tech Stack

- Python 3.10+
- Web: Flask (or similar) with Jinja templates

## Project Structure

```
Film_Mad_Chatbot/
├── film_mad_chatbot/   # Core package (NLU, memory, dialogue manager)
├── templates/          # HTML templates
├── static/             # CSS/JS assets
├── data/               # Films dataset, user memory store
├── web_app.py          # Web application entrypoint
├── requirements.txt
└── instructions.md
```

## Getting Started

Create a virtual environment and install dependencies:
```
python -m venv .venv
source .venv/bin/activate   # macOS/Linux
# .venv\\Scripts\\activate    # Windows PowerShell
pip install -r requirements.txt
```

Run the web app:
```
python web_app.py
# Visit http://localhost:5000
```

Run the CLI (example):
```
python -m film_mad_chatbot.cli
```

## Configuration

- Adjust data paths in `film_mad_chatbot/` modules as needed.
- Persist user memory in `data/user_memory.json` (default location).

## Testing

- Add tests under the package and run with `pytest` if configured.

## Deployment

- Serve the web app with Gunicorn/Uvicorn (if ASGI) or containerize with Docker.

## Contributing

PRs are welcome. Please follow Python style conventions and include tests for new functionality.

## License

Refer to the repository license if present; otherwise consult maintainers before redistribution.