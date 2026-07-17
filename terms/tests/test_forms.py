"""Tests for the terms app forms."""

from django.test import TestCase

from terms.forms import TermForm
from terms.models import Category, Term


class TermFormTests(TestCase):
    def test_declared_fields(self):
        self.assertEqual(
            list(TermForm().fields), ["categories", "short", "long", "description"]
        )

    def test_valid_form_saves_term(self):
        category = Category.objects.create(name="Networking")
        form = TermForm(
            data={
                "categories": [category.pk],
                "short": "DNS",
                "long": "Domain Name System",
                "description": "Name lookups.",
            }
        )
        self.assertTrue(form.is_valid(), form.errors)
        term = form.save()
        self.assertEqual(term.slug, "domain-name-system")
        self.assertEqual(list(term.categories.all()), [category])

    def test_empty_form_is_valid_because_fields_allow_blank(self):
        form = TermForm(data={})
        self.assertTrue(form.is_valid(), form.errors)
        form.save()
        self.assertEqual(Term.objects.count(), 1)
