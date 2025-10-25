"""
ASGI config for the School Management project.

It exposes the ASGI callable as a module-level variable named ``application``.
This allows asynchronous servers like Daphne or Uvicorn to serve your
application.
"""
from __future__ import annotations

import os
from django.core.asgi import get_asgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'school_management_backend.settings')

application = get_asgi_application()