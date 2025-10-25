#!/usr/bin/env python3
"""
Management utility for the School Management System backend.

This script provides a thin wrapper around Django's standard command line
interface. It sets the default settings module and delegates execution
to Django's management command dispatcher. This file is generated as part
of the project scaffolding and should not require modification in most
cases.
"""
import os
import sys


def main() -> None:
    """Run administrative tasks."""
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'school_management_backend.settings')
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc
    execute_from_command_line(sys.argv)


if __name__ == '__main__':
    main()