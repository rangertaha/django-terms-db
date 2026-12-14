"""Tests for the terms app REST API (serializers and viewsets)."""

from django.contrib.auth.models import Permission, User
from django.test import TestCase
from django.urls import reverse

from terms.models import Category, Term
from terms.serializers import CategorySerializer, TermSerializer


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

    def test_anonymous_cannot_create_or_delete(self):
        response = self.client.post("/api/terms/", {"long": "Secure Shell"})
        self.assertEqual(response.status_code, 403)
        response = self.client.delete(f"/api/terms/{self.low.pk}/")
        self.assertEqual(response.status_code, 403)
        self.assertEqual(Term.objects.count(), 2)

    def test_user_without_permission_cannot_create(self):
        self.client.force_login(User.objects.create_user("reader"))
        response = self.client.post("/api/terms/", {"long": "Secure Shell"})
        self.assertEqual(response.status_code, 403)

    def test_create_term(self):
        user = User.objects.create_user("editor")
        user.user_permissions.add(Permission.objects.get(codename="add_term"))
        self.client.force_login(user)
        response = self.client.post(
            "/api/terms/",
            {"short": "SSH", "long": "Secure Shell", "description": "Remote login."},
        )
        self.assertEqual(response.status_code, 201)
        term = Term.objects.get(long="Secure Shell")
        self.assertEqual(term.short, "SSH")
        self.assertEqual(term.slug, "secure-shell")


class CategoryAPIViewSetTests(TestCase):
    def test_list_endpoint(self):
        Category.objects.create(name="Networking")
        response = self.client.get("/api/categories/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()[0]["name"], "Networking")

    def test_anonymous_cannot_create(self):
        response = self.client.post("/api/categories/", {"name": "Networking"})
        self.assertEqual(response.status_code, 403)
        self.assertFalse(Category.objects.exists())


class RouterURLNameTests(TestCase):
    # The API routes use distinct basenames ("api-term", "api-category") so
    # their URL names no longer collide with the HTML views' "term-list" and
    # "term-detail" names; reversing each name is unambiguous.
    def test_api_names_reverse_to_api_urls(self):
        self.assertEqual(reverse("api-term-list"), "/api/terms/")
        self.assertEqual(reverse("api-term-detail", args=[1]), "/api/terms/1/")
        self.assertEqual(reverse("api-category-list"), "/api/categories/")

    def test_html_names_reverse_to_html_urls(self):
        self.assertEqual(reverse("term-list"), "/")
        self.assertEqual(reverse("term-detail", args=[1, "slug"]), "/detail/1/slug")
