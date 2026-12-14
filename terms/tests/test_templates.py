"""The app templates render with only the templates the README asks for."""

from pathlib import Path

from django.conf import settings
from django.test import TestCase, override_settings
from django.urls import reverse

from terms.models import Term

TEMPLATES_DIR = Path(__file__).parent / "templates"

MINIMAL_TEMPLATES = [
    {
        **settings.TEMPLATES[0],
        "DIRS": [TEMPLATES_DIR],
    }
]


@override_settings(TEMPLATES=MINIMAL_TEMPLATES)
class MinimalProjectTemplateTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.term = Term.objects.create(short="DNS", long="Domain Name System")

    def test_list_renders(self):
        response = self.client.get(reverse("term-list"))
        self.assertContains(response, "Domain Name System")

    def test_alphabet_list_renders(self):
        response = self.client.get(reverse("term-alphabet-list", args=["d"]))
        self.assertContains(response, "Domain Name System")

    def test_detail_renders(self):
        url = reverse("term-detail", args=[self.term.pk, self.term.slug])
        response = self.client.get(url)
        self.assertContains(response, "Domain Name System")
