"""Placeholder command for collecting terms (currently a no-op)."""

from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = "Backup each app's data with the dumpdata command"

    def handle(self, *args, **options):
        pass
