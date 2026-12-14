# django-terms-db

[![CI](https://github.com/rangertaha/django-terms-db/actions/workflows/ci.yml/badge.svg)](https://github.com/rangertaha/django-terms-db/actions/workflows/ci.yml)
[![Coverage](https://img.shields.io/endpoint?url=https://rangertaha.github.io/django-terms-db/coverage.json)](https://github.com/rangertaha/django-terms-db/actions/workflows/pages.yml)
[![PyPI](https://img.shields.io/pypi/v/django-terms-db)](https://pypi.org/project/django-terms-db/)
[![Python](https://img.shields.io/pypi/pyversions/django-terms-db)](https://pypi.org/project/django-terms-db/)
[![Docs](https://img.shields.io/badge/docs-github%20pages-blue)](https://rangertaha.github.io/django-terms-db/)
[![License](https://img.shields.io/github/license/rangertaha/django-terms-db)](LICENSE)

A Django app for a database of terms to look up, like acronyms and glossary
entries. Terms are grouped into categories and served through list and detail
pages, the Django admin and a REST API.

* `Term` and `Category` models with slugs set on save
* List, search, letter index and detail pages
* Admin for both models
* REST API at `api/terms/` and `api/categories/`, read-only unless the user
  has the model permissions

Docs: https://rangertaha.github.io/django-terms-db/

## Requirements

* Python 3.12+
* [Django](https://www.djangoproject.com/) 5.2
* [Django REST Framework](https://www.django-rest-framework.org/) 3.18

## Installation

```bash
pip install django-terms-db
```

## Configuration

Add the app and Django REST Framework to `INSTALLED_APPS`:

```python
INSTALLED_APPS = [
    # ...
    "rest_framework",
    "terms",
]
```

Include the URLs and run the migrations:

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

The templates extend your project's `base.html` and include
`snippets/navbar.html` and `snippets/pagination.html`. See
`example/templates/` for a working set.

## Usage

```python
from terms.models import Category, Term

category = Category.objects.create(name="Networking")
term = Term.objects.create(short="DNS", long="Domain Name System")
term.categories.add(category)
term.slug  # "domain-name-system"
```

With the URLs under `terms/` you get:

* `terms/` paginated list, search with `?q=dns`
* `terms/d` terms starting with a letter
* `terms/detail/<pk>/<slug>` one term
* `terms/api/terms/` and `terms/api/categories/` the REST API

Anyone can read from the API. Writes need the `add`, `change` or `delete`
permission on the model.

## Development

The `example/` project is the test harness and a demo site.

```bash
uv sync --group dev
uv run pytest
uv run ruff check . && uv run ruff format --check . && uv run mypy

cd example
uv run python manage.py migrate
uv run python manage.py runserver
```

## License

[MIT](LICENSE)
