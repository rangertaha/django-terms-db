"""Admin registrations for the terms app."""

from django.contrib import admin

from .models import Category, Term


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name",)
    search_fields = ("name",)


@admin.register(Term)
class TermAdmin(admin.ModelAdmin):
    list_display = ("short", "long", "description")
    search_fields = ("short", "long", "description")
    raw_id_fields = ("categories",)
