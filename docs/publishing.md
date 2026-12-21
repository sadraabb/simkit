# Publishing Guide

This project uses **PyPI Trusted Publishing** with GitHub Actions so releases can be published without storing API tokens.

## 1. Check Package Name Availability

The name `simkit` is already taken on PyPI. Before publishing, choose an available name in `pyproject.toml` under `[project] name = "..."`.

## 2. Add the GitHub Actions Workflow

Create `.github/workflows/publish.yml` in your repository:

```yaml
name: Publish to PyPI

on:
  release:
    types: [published]

jobs:
  pypi-publish:
    name: Upload release to PyPI
    runs-on: ubuntu-latest
    permissions:
      id-token: write

    steps:
      - name: Checkout repository
        uses: actions/checkout@v4

      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: "3.13"

      - name: Install build
        run: python -m pip install --upgrade pip build

      - name: Build package
        run: python -m build

      - name: Publish package to PyPI
        uses: pypa/gh-action-pypi-publish@release/v1
```

## 3. Configure Trusted Publishing on PyPI

In PyPI **Account settings → Publishing → Add a new pending publisher**:

- **PyPI Project Name:** exact `name` from `pyproject.toml`
- **Owner:** your GitHub username
- **Repository name:** your repository name
- **Workflow name:** `publish.yml`
- **Environment name:** leave empty (unless you add `environment:` in the workflow)

## 4. Create a Release

1. Update `version` in `pyproject.toml` and commit/push.
2. In GitHub, go to **Releases → Create a new release**.
3. Create a tag (e.g. `v0.1.0`) and click **Publish release**.
4. Watch progress in the **Actions** tab.
