"""Tests for the terms app models and pre_save signals."""

import time
from unittest import mock

from django.test import TestCase

import terms
from terms.models import ALPHABET, ALPHABET_CHOICES, Category, Term, get_alphabet


class AlphabetTests(TestCase):
    def test_alphabet_has_26_letters(self):
        self.assertEqual(len(ALPHABET), 26)
        self.assertEqual(ALPHABET[0], "A")
        self.assertEqual(ALPHABET[-1], "Z")

    def test_get_alphabet_yields_two_letter_pairs(self):
        pairs = list(get_alphabet())
        self.assertEqual(len(pairs), 26 * 26)
        self.assertEqual(pairs[0], "AA")
        self.assertEqual(pairs[-1], "ZZ")

    def test_alphabet_choices_shape(self):
        self.assertEqual(len(ALPHABET_CHOICES), 26 * 26)
        self.assertTrue(all(value == label for value, label in ALPHABET_CHOICES))


class VersionTests(TestCase):
    def test_version_string(self):
        self.assertEqual(terms.__version__, "0.0.1")
        self.assertEqual(terms.get_version(), "0.0.1")
        self.assertEqual(terms.get_version(short=True), "0.0.1")

    def test_prerelease_version_includes_level_and_serial(self):
        prerelease = dict(terms.__version_info__, releaselevel="beta", serial=2)
        with mock.patch.object(terms, "__version_info__", prerelease):
            self.assertEqual(terms.get_version(), "0.0.1b2")
            self.assertEqual(terms.get_version(short=True), "0.0.1")


class CategoryModelTests(TestCase):
    def test_str_returns_name(self):
        category = Category.objects.create(name="Networking")
        self.assertEqual(str(category), "Networking")

    def test_str_with_no_name_is_empty(self):
        category = Category.objects.create()
        self.assertEqual(str(category), "")

    def test_slug_generated_from_name_on_save(self):
        category = Category.objects.create(name="Operating Systems")
        self.assertEqual(category.slug, "operating-systems")

    def test_existing_slug_is_preserved(self):
        category = Category.objects.create(name="Networking", slug="custom")
        self.assertEqual(category.slug, "custom")

    def test_count_defaults_to_zero(self):
        category = Category.objects.create(name="Networking")
        self.assertEqual(category.count, 0)

    def test_ordering_by_name(self):
        Category.objects.create(name="Zeta")
        Category.objects.create(name="Alpha")
        names = list(Category.objects.values_list("name", flat=True))
        self.assertEqual(names, ["Alpha", "Zeta"])

    def test_verbose_name_plural(self):
        self.assertEqual(str(Category._meta.verbose_name_plural), "Categories")


class TermModelTests(TestCase):
    def test_str_returns_long(self):
        term = Term.objects.create(short="DNS", long="Domain Name System")
        self.assertEqual(str(term), "Domain Name System")

    def test_str_with_no_long_is_empty(self):
        term = Term.objects.create(short="DNS")
        self.assertEqual(str(term), "")

    def test_slug_generated_from_long_on_save(self):
        term = Term.objects.create(short="DNS", long="Domain Name System")
        self.assertEqual(term.slug, "domain-name-system")

    def test_existing_slug_is_preserved(self):
        term = Term.objects.create(long="Domain Name System", slug="dns")
        self.assertEqual(term.slug, "dns")

    def test_defaults(self):
        term = Term.objects.create(long="Kernel")
        self.assertEqual(term.rank, 0)
        self.assertFalse(term.active)

    def test_ordering_by_rank(self):
        Term.objects.create(long="Zsh", rank=2)
        Term.objects.create(long="Awk", rank=1)
        longs = list(Term.objects.values_list("long", flat=True))
        self.assertEqual(longs, ["Awk", "Zsh"])

    def test_categories_many_to_many(self):
        term = Term.objects.create(long="Kernel")
        category = Category.objects.create(name="Operating Systems")
        term.categories.add(category)
        self.assertEqual(list(category.terms.all()), [term])

    def test_timestamps_set_on_create(self):
        term = Term.objects.create(long="Kernel")
        self.assertIsNotNone(term.created)
        self.assertIsNotNone(term.updated)

    def test_timestamp_semantics(self):
        term = Term.objects.create(long="Kernel")
        original_created = term.created
        original_updated = term.updated
        time.sleep(0.01)
        term.description = "The core of an operating system."
        term.save()
        term.refresh_from_db()
        # "created" is set once at insert time (auto_now_add=True).
        self.assertEqual(term.created, original_created)
        # "updated" moves forward on every save (auto_now=True).
        self.assertGreater(term.updated, original_updated)
