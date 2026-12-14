# Usage

## Installation

Install the package:

```bash
pip install django-terms-db
```

Add the app and Django REST Framework to `INSTALLED_APPS`:

```python
INSTALLED_APPS = [
    # ...
    "rest_framework",
    "terms",
]
```

Include the URLs and create the tables:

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

## Models

`Term` has a `short` name (the acronym), a `long` name, a `description`, a
`rank` used for ordering, and a many-to-many `categories` field. The `slug` of
a term is set from its long name on the first save, and the `slug` of a
`Category` from its name, unless you set one yourself.

```python
from terms.models import Category, Term

category = Category.objects.create(name="Networking")
term = Term.objects.create(short="DNS", long="Domain Name System")
term.categories.add(category)

category.slug  # "networking"
term.slug  # "domain-name-system"
```

## URLs

With the URLs included under `terms/`:

| URL | URL name | What it serves |
| --- | --- | --- |
| `terms/` | `term-list` | Paginated list of terms, 50 per page |
| `terms/?q=<text>` | `term-list` | Terms whose short or long name contains `<text>` |
| `terms/<letter>` | `term-alphabet-list` | Terms whose long name starts with `<letter>`, any case |
| `terms/detail/<pk>/<slug>` | `term-detail` | One term |
| `terms/api/terms/` | `api-term-list` | Terms API |
| `terms/api/categories/` | `api-category-list` | Categories API |

The API also has `api-term-detail` and `api-category-detail` routes for single
objects, and the root `terms/api/` lists the endpoints.

## API permissions

Anyone can read from the API. Creating, changing or deleting a term or
category needs the matching model permission (`terms.add_term`,
`terms.change_term`, `terms.delete_term` and the same for `category`), which
superusers have. Grant them to users or groups in the admin.

To use different rules, subclass the viewsets and set `permission_classes`:

```python
from rest_framework.permissions import IsAdminUser

from terms.views import TermAPIViewSet


class AdminOnlyTermAPIViewSet(TermAPIViewSet):
    permission_classes = [IsAdminUser]
```

## Templates

The app ships `terms/term_list.html` and `terms/term_detail.html`. They extend
a `base.html` from your project and include `snippets/navbar.html` and
`snippets/pagination.html`, so your project needs those three templates.
`base.html` should define the `navbar`, `breadcrumb`, `lsidebar`, `rsidebar`
and `content` blocks. The `example/templates/` folder in the repository has a
working set based on Bootstrap 3.

To change the pages, override `terms/term_list.html` or
`terms/term_detail.html` in your project's template folder.

## Example project

The repository has an example project that is also the test harness:

```bash
git clone https://github.com/rangertaha/django-terms-db.git
cd django-terms-db
uv sync --group dev
cd example
uv run python manage.py migrate
uv run python manage.py runserver
```
