# Changelog

All notable changes to this project are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [0.2.0] - 2026-12-13
### Changed
- The REST API is read-only for anonymous users. Creating, changing or
  deleting terms and categories needs the model's add, change or delete
  permission (`DjangoModelPermissionsOrAnonReadOnly`). Before, anyone could
  write.
- Search (`?q=`) matches the short name as well as the long name.
- Raised the floors to Django 5.2.20 and Django REST Framework 3.18.3.
- `terms.__version__` is the package version; it said 0.0.1 in 0.1.0.

### Removed
- The `collect_terms` and `linux_terms` management commands, which did
  nothing.
- The `snippets/disqus.html` include from `terms/term_detail.html`.
- `terms.get_version()` and `terms.__version_info__`.

### Fixed
- The letter index (`/<letter>`) was case-sensitive on PostgreSQL, so the
  lowercase links in the templates found nothing.
- A category or term saved without a name got the slug `none`, and a second
  nameless category failed the unique slug constraint.
- The detail page raised `TemplateDoesNotExist` in projects without a
  `snippets/disqus.html` template.

## [0.1.0] - 2026-12-13
### Added
- Registered `CategoryAPIViewSet` with the API router: the REST API now
  serves `/api/categories/` (basename `api-category`).
- Test suite for the `terms` app (61 tests): models and slug signals,
  timestamp field behavior, admin registration and admin views, management
  commands, HTML views/URLs, REST API viewsets and router URL names,
  serializers, and forms.
- Ruff (lint + format) and mypy configuration in `pyproject.toml`, plus a
  `dev` dependency group (`ruff`, `mypy`, `coverage`).
- Lint job in CI (Ruff format check, Ruff lint, mypy) alongside the test
  matrix.
- Project URLs (`Issues`, `Changelog`) in the package metadata.
- Initial database migration for the `terms` app (`0001_initial`).
- GitHub Actions CI test matrix and a PyPI publish workflow using Trusted
  Publishing (OIDC).

### Changed
- Rewrote the README: what-it-is summary, badges, install/usage/configuration
  instructions, URL table, and development workflow with `uv`.
- Raised the minimum supported Python to **3.12** (`requires-python = ">=3.12"`,
  per SPEC 0) and added Python 3.14 to the trove classifiers and CI test matrix
  (now 3.12–3.14).
- Bumped Django REST Framework constraint to `>=3.17` (resolves to 3.17.1);
  Django stays on the **5.2 LTS** line (resolves to 5.2.16).
- Removed obsolete `# -*- coding: utf-8 -*-` declarations (Ruff pyupgrade
  pass for the Python 3.12 baseline).
- Target **Django 5.2 LTS** and **Django REST Framework** (previously
  Django 1.9 / DRF 3.3).
- Migrated packaging from `setup.py`/`MANIFEST.in`/`requirements.txt` to a
  PEP 621 `pyproject.toml` with the Hatchling build backend.
- Modernized app code to the Django 5.2 baseline:
  - `ugettext_lazy` → `gettext_lazy`
  - `__unicode__` → `__str__`
  - `django.conf.urls.url`/`patterns` → `django.urls.path`/`re_path`
  - `MIDDLEWARE_CLASSES` → `MIDDLEWARE` (dropped removed
    `SessionAuthenticationMiddleware`)
  - removed the obsolete `TEMPLATE_DEBUG` setting and `null=True` on the
    `ManyToManyField`
  - template `{% load staticfiles %}` → `{% load static %}`
  - f-strings and plain `super()`
- Set `DEFAULT_AUTO_FIELD = BigAutoField` in the example project.

### Removed
- Unused `django-fontawesome` dependency.

### Fixed
- Swapped timestamp semantics on `Term`: `created` used `auto_now=True`
  (refreshed on every save) and `updated` used `auto_now_add=True` (frozen at
  insert). Now `created` is set once at insert (`auto_now_add=True`) and
  `updated` refreshes on every save (`auto_now=True`); migration
  `0002_alter_term_created_alter_term_updated`.
- `TermViewAlphabetList.template_name` was `"term_list.html"` (missing the
  app prefix) and only rendered via the `ListView` model-template fallback;
  now set to `"terms/term_list.html"`.
- API router URL names (`term-list`, `term-detail`) collided with the HTML
  views' URL names, so `reverse()` resolved to the HTML views. The router now
  registers the Term viewset with `basename="api-term"` (names
  `api-term-list`/`api-term-detail`); all URL paths are unchanged.
- Serializer and form referenced non-existent model fields (`title`, `code`);
  corrected to the actual fields (`short`, `long`). `CategorySerializer` now
  uses fields that exist on `Category` (`slug`, `name`, `count`).

[Unreleased]: https://github.com/rangertaha/django-terms-db/compare/v0.2.0...HEAD
[0.2.0]: https://github.com/rangertaha/django-terms-db/compare/v0.1.0...v0.2.0
[0.1.0]: https://github.com/rangertaha/django-terms-db/releases/tag/v0.1.0
