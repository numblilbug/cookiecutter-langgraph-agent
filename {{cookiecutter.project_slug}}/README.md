# {{ cookiecutter.project_name }}

{{ cookiecutter.description }}

## Setup

```bash
uv sync --all-groups
cp .env.example .env   # fill in API keys
```

## Install Cursor skills (one-time per machine)

```bash
npx skills add langchain-ai/langchain-skills --skill '*' --yes --agent cursor
```

Skills are installed to `.agents/skills/` (gitignored).

## Run CLI

```bash
uv run {{ cookiecutter.project_slug }}
# or
uv run python -m {{ cookiecutter.package_name }}
```

## Run Streamlit prototype

```bash
uv run streamlit run src/{{ cookiecutter.package_name }}/app/streamlit_app.py
```

## Lint

```bash
uv run ruff check src
uv run ruff format src
```
