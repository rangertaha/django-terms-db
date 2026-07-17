"""Tests for the terms app admin registration."""

from django.contrib import admin
from django.contrib.auth.models import User
from django.test import TestCase

from terms.admin import CategoryAdmin, TermAdmin
from terms.models import Category, Term


class AdminRegistrationTests(TestCase):
    def test_term_registered_with_term_admin(self):
        self.assertIn(Term, admin.site._registry)
        self.assertIsInstance(admin.site._registry[Term], TermAdmin)

    def test_category_registered_with_category_admin(self):
        self.assertIn(Category, admin.site._registry)
        self.assertIsInstance(admin.site._registry[Category], CategoryAdmin)

    def test_term_admin_options(self):
        self.assertEqual(TermAdmin.list_display, ("short", "long", "description"))
        self.assertEqual(TermAdmin.search_fields, ("short", "long", "description"))
        self.assertEqual(TermAdmin.raw_id_fields, ("categories",))

    def test_category_admin_options(self):
        self.assertEqual(CategoryAdmin.list_display, ("name",))
        self.assertEqual(CategoryAdmin.search_fields, ("name",))


class AdminViewTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.superuser = User.objects.create_superuser(
            username="admin", email="admin@example.com", password="password"
        )
        cls.term = Term.objects.create(short="DNS", long="Domain Name System")
        cls.category = Category.objects.create(name="Networking")

    def setUp(self):
        self.client.force_login(self.superuser)

    def test_term_changelist_renders(self):
        response = self.client.get("/admin/terms/term/")
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Domain Name System")

    def test_category_changelist_renders(self):
        response = self.client.get("/admin/terms/category/")
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Networking")

    def test_term_change_form_renders(self):
        response = self.client.get(f"/admin/terms/term/{self.term.pk}/change/")
        self.assertEqual(response.status_code, 200)

    def test_term_changelist_search(self):
        response = self.client.get("/admin/terms/term/", {"q": "DNS"})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Domain Name System")
