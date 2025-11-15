# Contributing to `manifest`

Thanks for your interest in improving **manifest** 💾🌲  
This document covers the basics of how to work on the project and what happens when you open a pull request.

---

## Table of Contents

- [Project layout](#project-layout)
- [Getting started](#getting-started)
  - [Option A — Standard venv + pip](#option-a--standard-python-venv-pip)
  - [Option B — Using Poetry](#option-b--using-poetry-recommended-for-contributors)
- [Running tests](#running-tests)
- [Using the CLI locally](#using-the-cli-locally)
- [GitHub Actions CI](#github-actions-ci)
- [Opening a pull request](#opening-a-pull-request)
- [Style & conventions](#style--conventions)

---

## Project layout

The core code lives under `src/manifest`:

```text
src/manifest/
  cli.py          # CLI entrypoint (manifest command)
  scanner.py      # Filesystem scanner → ManifestNode tree
  model.py        # ManifestNode tree model
  description.py  # DescriptionSpec + extraction logic
  renderers/
    markdown.py   # Markdown table output
    tree_indent.py
    tree_box.py
````

Tests live in `tests/`, and there are a few sample files in `examples/`.

---

## Getting started

1. **Fork** the repository on GitHub.
2. **Clone** your fork:

   ```bash
   git clone https://github.com/<your-username>/manifest.git
   cd manifest
   ```

You can now choose one of two workflows depending on your preference:

---

### Option A — Standard Python venv (pip)

1. Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   source .venv/bin/activate            # macOS/Linux
   # or:
   .venv\Scripts\activate               # Windows
   ```

2. Install the package in editable/development mode:

   ```bash
   python -m pip install --upgrade pip
   pip install -e .
   ```

3. (Optional) Install test dependencies:

   ```bash
   pip install pytest
   ```

Now you can run the CLI:

```bash
manifest .
```

---

### Option B — Using Poetry (recommended for contributors)

If you prefer **Poetry** for dependency + environment management, use this workflow:

1. Install dependencies:

   ```bash
   poetry install
   ```

   This will:

   * create a virtual environment (unless configured otherwise)
   * install the project and its dependencies in dev mode

2. Enter the Poetry shell:

   ```bash
   poetry shell
   ```

   Now you can run the CLI locally:

   ```bash
   manifest .
   ```

   Or, run commands without entering the shell:

   ```bash
   poetry run manifest .
   ```

3. Running tests with Poetry:

   ```bash
   poetry run pytest -q
   ```

**Optional:** If you want Poetry to always create venvs inside the project directory:

```bash
poetry config virtualenvs.in-project true
```

This results in:

```text
manifest/
  .venv/
  src/
  tests/
```

---

### Summary: pip vs Poetry

You can contribute using **either** workflow — both are supported.

| Task         | pip + venv                  | Poetry                           |
| ------------ | --------------------------- | -------------------------------- |
| Create env   | `python -m venv .venv`      | auto-managed by `poetry install` |
| Activate env | `source .venv/bin/activate` | `poetry shell`                   |
| Install deps | `pip install -e .`          | `poetry install`                 |
| Run CLI      | `manifest .`                | `poetry run manifest .`          |
| Run tests    | `pytest`                    | `poetry run pytest`              |

---

## Running tests

With **pip + venv**:

```bash
pytest -q
```

With **Poetry**:

```bash
poetry run pytest -q
```

Tests live under `tests/`:

```text
tests/
  test_scanner.py
  test_description.py
  test_renderers.py
```

If you add new features, please add or update tests when possible.

---

## Using the CLI locally

Once the project is installed (via pip or Poetry), you can run:

```bash
# Basic usage
manifest .

# Markdown table
manifest . --format markdown

# ASCII tree (indented)
manifest . --format tree

# ASCII tree (box-drawing)
manifest . --format tree-box

# Limit depth
manifest . --format tree --depth 2

# Custom description delimiter
manifest . --desc-mode between-delimiters --desc-delimiter "#:file-desc:"
```

With Poetry, just prefix with `poetry run` if you’re not in the Poetry shell:

```bash
poetry run manifest . --format tree-box
```

---

## GitHub Actions CI

This repo includes a GitHub Actions workflow at:

```text
.github/workflows/ci.yml
```

You don’t need deep GitHub Actions knowledge, but here’s what happens automatically:

1. On **push** to `main` / `master`, and on every **pull request**:

   * GitHub:

     * checks out the repo
     * sets up Python (3.9–3.12)
     * installs **Poetry**
     * runs `poetry install`
     * runs `poetry run pytest`

2. After tests pass, a second job:

   * installs Poetry again
   * runs `poetry install`
   * executes a small **smoke test** of the `manifest` CLI against `examples/sample_project` in all formats:

     * `markdown`
     * `tree`
     * `tree-box`

You’ll see CI status (✅ / ❌) on your pull requests.
If CI fails, click “Details” next to the failing job to see logs and fix the issue.

You do **not** need to manually trigger anything.

---

## Opening a pull request

1. Create a feature branch:

   ```bash
   git checkout -b feature/my-awesome-change
   ```

2. Make your changes. Add or update tests if you can.

3. Run tests locally (pip or Poetry, whichever you’re using):

   ```bash
   # pip
   pytest -q

   # or Poetry
   poetry run pytest -q
   ```

4. Commit and push:

   ```bash
   git add .
   git commit -m "Describe what you changed"
   git push origin feature/my-awesome-change
   ```

5. Open a **Pull Request** from your branch to the main repo’s `main` (or `master`) branch.

In the PR description, briefly explain:

* What you changed
* Why you changed it
* Any edge cases or limitations you’re aware of

---

## Style & conventions

To keep the project simple and approachable:

* **Python**: 3.9+
* **Code style**: follow the existing style (standard Python, type hints where helpful).
* **Docstrings**: short, clear, and factual.
* **Dependencies**: keep the core light; avoid heavy frameworks unless there’s a strong reason.

If you’re unsure about naming, design, or behavior, feel free to ask in an issue or leave questions in your PR description — discussion is welcome.

---

Thanks again for contributing 🙌
Every improvement makes `manifest` more useful for everyone.

