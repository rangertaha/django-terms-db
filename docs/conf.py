import os
import sys
from importlib.metadata import version as package_version
from pathlib import Path

import django

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "example"))
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "settings")
django.setup()

project = "django-terms-db"
author = "Rangertaha"
copyright = "2016, Rangertaha"
release = package_version("django-terms-db")
version = ".".join(release.split(".")[:2])

extensions = [
    "myst_parser",
    "sphinx.ext.autodoc",
    "sphinx.ext.intersphinx",
    "sphinx.ext.napoleon",
]

source_suffix = {".md": "markdown"}
exclude_patterns = ["_build"]

autodoc_class_signature = "separated"
autodoc_member_order = "bysource"

intersphinx_mapping = {
    "python": ("https://docs.python.org/3", None),
    "django": (
        "https://docs.djangoproject.com/en/5.2/",
        "https://docs.djangoproject.com/en/5.2/_objects/",
    ),
}

myst_heading_anchors = 3

html_theme = "furo"
html_title = f"django-terms-db {release}"
