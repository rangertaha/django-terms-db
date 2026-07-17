# django-terms-db

[![CI](https://github.com/Rangertaha/django-terms-db/actions/workflows/ci.yml/badge.svg)](https://github.com/Rangertaha/django-terms-db/actions/workflows/ci.yml)
[![Python](https://img.shields.io/badge/python-3.12%20%7C%203.13%20%7C%203.14-blue)](https://www.python.org/)
[![Django](https://img.shields.io/badge/django-5.2%20LTS-092e20)](https://www.djangoproject.com/)
[![License: MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE)

A reusable Django app that stores a database of terms (acronyms, glossary
entries) with categories, and exposes them through browsable list/detail
pages, the Django admin, and a REST API.

## What it provides

- `Term` and `Category` models with automatic slug generation
- List, alphabetical-index, search, and detail views with templates
- Django admin integration for both models
- A REST API (`/api/terms/`, `/api/categories/`) built on Django REST
  Framework
- `collect_terms` and `linux_terms` management command stubs

## Install

```bash
pip install django-terms-db
```

Then add the app (and Django REST Framework) to `INSTALLED_APPS` in your
project settings:

```python
INSTALLED_APPS = [
    # ...
    "terms",
    "rest_framework",
]
```

Wire up the URLs and run the migrations:

```python
# urls.py
from django.urls import include, path

urlpatterns = [
    path("terms/", include("terms.urls")),
]
```

```bash
python manage.py migrate terms
```

## Usage

```python
from terms.models import Category, Term

category = Category.objects.create(name="Networking")   # slug: "networking"
term = Term.objects.create(short="DNS", long="Domain Name System")
term.categories.add(category)
term.slug  # "domain-name-system" (generated on save)
```

With the URLs mounted at `terms/`, the app serves:

| URL | Description |
| --- | --- |
| `terms/` | Paginated term list; filter with `?q=<text>` |
| `terms/<letter>` | Terms whose long name starts with `<letter>` |
| `terms/detail/<pk>/<slug>` | Term detail page |
| `terms/api/terms/` | Terms REST API (list/create/retrieve/update/delete) |
| `terms/api/categories/` | Categories REST API (list/create/retrieve/update/delete) |

## Configuration

The app works without extra settings. The templates extend a `base.html`
template and include `snippets/navbar.html` and `snippets/pagination.html`,
so provide those in your project (see `example/templates/` for a working
reference) or override `terms/term_list.html` and `terms/term_detail.html`.

## Development

The repository ships an example project (`example/`) used as the test
harness. Dependencies are managed with [uv](https://docs.astral.sh/uv/):

```bash
uv venv
uv pip install -e . --group dev

# Run the test suite
cd example && uv run python manage.py test terms

# Coverage
cd example && uv run coverage run --source=terms manage.py test terms && uv run coverage report

# Lint / format / type-check
uvx ruff format .
uvx ruff check .
uv run mypy terms

# Run the demo site
cd example && uv run python manage.py migrate && uv run python manage.py runserver
```

## License

[MIT](LICENSE)
