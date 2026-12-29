# Contributing

Bug reports and pull requests are welcome.

## Development

The project uses [uv](https://docs.astral.sh/uv/). The `example/` project is
the test harness and a demo site.

```sh
uv sync --group dev
```

Run `make` to list the development tasks. Before opening a pull request,
use `make check` to run the CI checks for your Python version, including
the documentation build and dependency audit.

To run just the code checks and tests directly:

```sh
uv run ruff check .
uv run ruff format --check .
uv run mypy
uv run pytest
```

If you change a model, add the migration from the example project:

```sh
cd example && uv run python manage.py makemigrations terms
```

## Pull requests

Keep a pull request to one change, add a test for any bug it fixes, and add a
line under `## [Unreleased]` in `CHANGELOG.md` for anything a user would notice.
