"""Tests for the terms app HTML views and URL configuration."""

from django.test import RequestFactory, TestCase
from django.urls import reverse

from terms.models import Category, Term
from terms.views import TermViewAlphabetList


class TermListViewTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.dns = Term.objects.create(short="DNS", long="Domain Name System", rank=1)
        cls.kernel = Term.objects.create(long="Kernel", rank=2)
        cls.category = Category.objects.create(name="Networking")

    def test_list_renders(self):
        response = self.client.get(reverse("term-list"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "terms/term_list.html")
        self.assertContains(response, "Domain Name System")
        self.assertContains(response, "Kernel")

    def test_list_context_includes_categories(self):
        response = self.client.get(reverse("term-list"))
        self.assertIn(self.category, response.context["categories"])

    def test_search_query_filters_by_long(self):
        response = self.client.get(reverse("term-list"), {"q": "domain"})
        self.assertEqual(list(response.context["object_list"]), [self.dns])

    def test_term_without_slug_links_to_detail(self):
        term = Term.objects.create(short="TTY", rank=5)
        response = self.client.get(reverse("term-list"))
        self.assertContains(response, f'href="/detail/{term.pk}/"')

    def test_search_query_matches_short(self):
        response = self.client.get(reverse("term-list"), {"q": "dns"})
        self.assertEqual(list(response.context["object_list"]), [self.dns])

    def test_search_query_with_no_match_is_empty(self):
        response = self.client.get(reverse("term-list"), {"q": "nope-nothing"})
        self.assertEqual(list(response.context["object_list"]), [])

    def test_list_is_paginated_by_50(self):
        for i in range(60):
            Term.objects.create(long=f"Bulk term {i}", rank=10 + i)
        response = self.client.get(reverse("term-list"))
        self.assertTrue(response.context["is_paginated"])
        self.assertEqual(len(response.context["object_list"]), 50)
        page2 = self.client.get(reverse("term-list"), {"page": 2})
        self.assertEqual(page2.status_code, 200)


class TermAlphabetListViewTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.dns = Term.objects.create(long="Domain Name System", rank=1)
        cls.kernel = Term.objects.create(long="Kernel", rank=2)

    def _get_view(self, alphabet):
        view = TermViewAlphabetList()
        view.request = RequestFactory().get(f"/{alphabet}")
        view.kwargs = {"alphabet": alphabet}
        return view

    def test_queryset_filters_by_leading_letter(self):
        view = self._get_view("D")
        self.assertEqual(list(view.get_queryset()), [self.dns])

    def test_lowercase_letter_matches(self):
        # The index links in the templates use lowercase letters. SQLite's
        # LIKE ignores case either way, so also check the lookup, which is
        # case-sensitive on PostgreSQL.
        response = self.client.get(reverse("term-alphabet-list", args=["d"]))
        self.assertEqual(list(response.context["object_list"]), [self.dns])
        lookup = self._get_view("d").get_queryset().query.where.children[0]
        self.assertEqual(lookup.lookup_name, "istartswith")

    def test_context_includes_alphabet(self):
        view = self._get_view("D")
        view.object_list = view.get_queryset()
        context = view.get_context_data()
        self.assertEqual(context["alphabet"], "D")

    def test_url_resolves_single_letter(self):
        self.assertEqual(reverse("term-alphabet-list", args=["d"]), "/d")

    def test_get_renders_app_template(self):
        self.assertEqual(TermViewAlphabetList.template_name, "terms/term_list.html")
        response = self.client.get(reverse("term-alphabet-list", args=["D"]))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "terms/term_list.html")
        self.assertEqual(list(response.context["object_list"]), [self.dns])


class TermDetailViewTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.term = Term.objects.create(short="DNS", long="Domain Name System")
        cls.category = Category.objects.create(name="Networking")

    def test_detail_renders(self):
        url = reverse("term-detail", args=[self.term.pk, self.term.slug])
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "terms/term_detail.html")
        self.assertEqual(response.context["object"], self.term)

    def test_detail_context_includes_categories(self):
        url = reverse("term-detail", args=[self.term.pk, self.term.slug])
        response = self.client.get(url)
        self.assertIn(self.category, response.context["categories"])

    def test_detail_unknown_pk_returns_404(self):
        response = self.client.get(reverse("term-detail", args=[99999, "missing"]))
        self.assertEqual(response.status_code, 404)
