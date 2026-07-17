# Changelog

All notable changes to this project are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

No version has been tagged or published yet; all work to date (initial
development in 2016 and the 2026 modernization) is listed under Unreleased.

## [Unreleased]

### Added
- Test suite for the `terms` app (59 tests): models and slug signals, current
  timestamp field behavior, admin registration and admin views, management
  commands, HTML views/URLs, REST API viewsets, serializers, and forms.
- Ruff (lint + format) and mypy configuration in `pyproject.toml`, plus a
  `dev` dependency group (`ruff`, `mypy`, `coverage`).
- Lint job in CI (Ruff format check, Ruff lint, mypy) alongside the test
  matrix.
- Project URLs (`Issues`, `Changelog`) in the package metadata.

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
- Target **Django 5.2 LTS** and **Django REST Framework 3.16+** (previously
  Django 1.9 / DRF 3.3).
- Set `requires-python = ">=3.10"` (supported Python window per SPEC 0).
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

### Fixed
- Serializer and form referenced non-existent model fields (`title`, `code`);
  corrected to the actual fields (`short`, `long`). `CategorySerializer` now
  uses fields that exist on `Category` (`slug`, `name`, `count`).

### Added
- Initial database migration for the `terms` app (`0001_initial`).
- GitHub Actions CI (test matrix across Python 3.10–3.13) and a PyPI publish
  workflow using Trusted Publishing (OIDC).

### Removed
- Unused `django-fontawesome` dependency.
