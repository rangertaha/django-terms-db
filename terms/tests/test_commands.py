"""Tests for the terms app management commands.

Both commands currently have no-op ``handle()`` implementations; these tests
pin that behavior (registered, callable, no output, no side effects) without
touching the network or the filesystem.
"""

from io import StringIO
from unittest import mock

from django.core.management import call_command, get_commands
from django.test import TestCase

from terms.models import Category, Term


class CommandRegistrationTests(TestCase):
    def test_commands_are_registered_to_terms_app(self):
        commands = get_commands()
        self.assertEqual(commands.get("collect_terms"), "terms")
        self.assertEqual(commands.get("linux_terms"), "terms")


class CollectTermsCommandTests(TestCase):
    def test_runs_without_error_and_produces_no_output(self):
        stdout, stderr = StringIO(), StringIO()
        call_command("collect_terms", stdout=stdout, stderr=stderr)
        self.assertEqual(stdout.getvalue(), "")
        self.assertEqual(stderr.getvalue(), "")

    def test_creates_no_database_rows(self):
        call_command("collect_terms")
        self.assertEqual(Term.objects.count(), 0)
        self.assertEqual(Category.objects.count(), 0)

    def test_spawns_no_subprocesses(self):
        # Guard against future network or shell side effects sneaking into
        # the currently empty handler.
        with (
            mock.patch("subprocess.run") as run,
            mock.patch("subprocess.Popen") as popen,
        ):
            call_command("collect_terms")
        run.assert_not_called()
        popen.assert_not_called()


class LinuxTermsCommandTests(TestCase):
    def test_runs_without_error_and_produces_no_output(self):
        stdout, stderr = StringIO(), StringIO()
        call_command("linux_terms", stdout=stdout, stderr=stderr)
        self.assertEqual(stdout.getvalue(), "")
        self.assertEqual(stderr.getvalue(), "")

    def test_creates_no_database_rows(self):
        call_command("linux_terms")
        self.assertEqual(Term.objects.count(), 0)
        self.assertEqual(Category.objects.count(), 0)

    def test_spawns_no_subprocesses(self):
        with (
            mock.patch("subprocess.run") as run,
            mock.patch("subprocess.Popen") as popen,
        ):
            call_command("linux_terms")
        run.assert_not_called()
        popen.assert_not_called()
