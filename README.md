# SQA1 Marked Exemplar: Zara

Zara treated the bookings feature from the labs as if it were her Assignment 1 feature. Read the marked feedback first, then look at the evidence it refers to.

## 📚 Contents

- **📋 [Marked Exemplar Feedback](./SQA1_Marked_Exemplar_-_Zara.md)**: marks and feedback against the Assignment 1 rubric
- [`sqa1-labs-zara/`](./sqa1-labs-zara/): her project, with its original Git history included in this repository
  - See the evidence summary at the top of its [README](./sqa1-labs-zara/README.md)
  - Quality measures and release recommendation in [`QUALITY.md`](./sqa1-labs-zara/QUALITY.md)
- [`ISSUES.md`](./ISSUES.md) and [`PULL-REQUESTS.md`](./PULL-REQUESTS.md): her issues and pull request descriptions

The original project history can be viewed with `git log be1afc98951546f4397afe879e118f5b3881f9c8`.
Files in those earlier commits are at the repository root, before they were placed in `sqa1-labs-zara/`.

## 🚀 Running in Codespace

The easiest way to explore this exemplar is to open it in a GitHub Codespace:

1. Click the **Code** button on the GitHub repository
2. Select **Codespaces** tab
3. Click **Create codespace on main**

Once the Codespace opens, run:

```bash
cd sqa1-labs-zara
uv sync
uv run pytest --cov=app
```

## 💻 Running Locally

If you prefer to run locally or already have the repository cloned:

```bash
cd sqa1-labs-zara
uv sync
uv run pytest --cov=app
```

The application uses Python with `uv` for dependency management. If you don't have `uv` installed, see the [uv installation guide](https://docs.astral.sh/uv/getting-started/installation/).
