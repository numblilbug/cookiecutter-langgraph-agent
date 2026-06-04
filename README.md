# LangGraph Assistant Cookiecutter

Cookiecutter template for LangGraph + Streamlit projects with [uv](https://docs.astral.sh/uv/), Ruff, and [langchain-skills](https://github.com/langchain-ai/langchain-skills) for Cursor.

## Prerequisites

- [uv](https://docs.astral.sh/uv/getting-started/installation/)
- [cookiecutter](https://cookiecutter.readthedocs.io/) — `uv tool install cookiecutter`
- [Node.js](https://nodejs.org/) — required for the post-generation hook that installs Cursor skills

## Usage

```bash
cookiecutter /path/to/cookiecutter-template
```

You will be prompted for:

| Variable | Default | Description |
|----------|---------|-------------|
| `project_name` | My Assistant | Human-readable name |
| `project_slug` | auto | Kebab-case name (PyPI / CLI) |
| `package_name` | auto | Snake-case Python package |
| `description` | … | Short project description |
| `python_version` | 3.11 | Minimum Python version |

The post-generation hook will:

1. Run `uv lock` and `uv sync --all-groups` (creates `.venv` and `uv.lock`)
2. Initialize a git repository with an initial commit (includes `uv.lock`)
3. Install langchain-skills into `.agents/skills/` (gitignored — re-run `npx skills add langchain-ai/langchain-skills --skill '*' --yes --agent cursor` on other machines)

## Generated project layout

```
my-assistant/
├── .env.example
├── .gitignore
├── .python-version
├── pyproject.toml
├── uv.lock
├── README.md
└── src/
    └── my_assistant/
        ├── __init__.py
        ├── __main__.py          # CLI entry point
        ├── app/
        │   └── streamlit_app.py
        ├── graph/
        │   ├── graph.py
        │   └── state.py
        ├── nodes/
        └── prompts/
```

## After generation

```bash
cd my-assistant
cp .env.example .env   # fill in API keys
uv run my-assistant    # CLI
uv run streamlit run src/my_assistant/app/streamlit_app.py
```
