"""
ASGI config for configuracao project.

It exposes the ASGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/6.0/howto/deployment/asgi/
"""

import os

from django.core.asgi import get_asgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'configuracao.settings')
django_asgi_app = get_asgi_application()

# Gestão de relógio via WebSocket desativada por segurança (somente HTTP ativo).
application = django_asgi_app
