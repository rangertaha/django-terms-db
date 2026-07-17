"""Tests for the terms app REST API (serializers and viewsets)."""

from django.test import TestCase
from rest_framework.test import APIRequestFactory

from terms.models import Category, Term
from terms.serializers import CategorySerializer, TermSerializer
from terms.views import CategoryAPIViewSet


class TermSerializerTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.term = Term.objects.create(
            short="DNS", long="Domain Name System", description="Name lookups.", rank=3
        )
        cls.category = Category.objects.create(name="Networking")
        cls.term.categories.add(cls.category)

    def test_serialized_fields(self):
        data = TermSerializer(self.term).data
        self.assertEqual(
            set(data),
            {
                "rank",
                "categories",
                "short",
                "long",
                "description",
                "created",
                "updated",
            },
        )
        self.assertEqual(data["short"], "DNS")
        self.assertEqual(data["long"], "Domain Name System")
        self.assertEqual(data["rank"], 3)

    def test_categories_rendered_as_names(self):
        data = TermSerializer(self.term).data
        self.assertEqual(data["categories"], ["Networking"])


class CategorySerializerTests(TestCase):
    def test_serialized_fields(self):
        category = Category.objects.create(name="Networking")
        data = CategorySerializer(category).data
        self.assertEqual(set(data), {"slug", "name", "count"})
        self.assertEqual(data["name"], "Networking")
        self.assertEqual(data["slug"], "networking")
        self.assertEqual(data["count"], 0)


class TermAPIViewSetTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.low = Term.objects.create(long="Awk", rank=1)
        cls.high = Term.objects.create(long="Zsh", rank=9)

    def test_list_endpoint(self):
        response = self.client.get("/api/terms/")
        self.assertEqual(response.status_code, 200)
        longs = [item["long"] for item in response.json()]
        self.assertIn("Awk", longs)
        self.assertIn("Zsh", longs)

    def test_list_ordered_by_rank_descending(self):
        response = self.client.get("/api/terms/")
        longs = [item["long"] for item in response.json()]
        self.assertEqual(longs, ["Zsh", "Awk"])

    def test_create_term(self):
        response = self.client.post(
            "/api/terms/",
            {"short": "SSH", "long": "Secure Shell", "description": "Remote login."},
        )
        self.assertEqual(response.status_code, 201)
        term = Term.objects.get(long="Secure Shell")
        self.assertEqual(term.short, "SSH")
        self.assertEqual(term.slug, "secure-shell")


class CategoryAPIViewSetTests(TestCase):
    # The router only registers the Term viewset, so the Category viewset is
    # exercised directly rather than through a URL.
    def test_list_action(self):
        Category.objects.create(name="Networking")
        view = CategoryAPIViewSet.as_view({"get": "list"})
        request = APIRequestFactory().get("/api/categories/")
        response = view(request)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data[0]["name"], "Networking")
