from asgiref.local import Local

# Armazenamento isolado por contexto de requisição (compatível com ASGI/Uvicorn e threads)
_local_storage = Local()


class UsuarioMiddleware:
    """Anota o usuário da requisição atual com limpeza obrigatória no finally."""
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        _local_storage.user = getattr(request, 'user', None)
        try:
            return self.get_response(request)
        finally:
            _local_storage.user = None


class RoteadorApresentacao:
    """Roteador que desvia os dados se o usuário for de teste."""

    USUARIO_TESTE = 'apresentacao'

    def db_for_read(self, model, **hints):
        if model._meta.app_label != 'core':
            return None

        usuario = getattr(_local_storage, 'user', None)
        if usuario and usuario.is_authenticated and getattr(usuario, 'username', '') == self.USUARIO_TESTE:
            return 'banco_teste'

        return None

    def db_for_write(self, model, **hints):
        if model._meta.app_label != 'core':
            return None

        usuario = getattr(_local_storage, 'user', None)
        if usuario and usuario.is_authenticated and getattr(usuario, 'username', '') == self.USUARIO_TESTE:
            return 'banco_teste'

        return None

    def allow_relation(self, obj1, obj2, **hints):
        return True

    def allow_migrate(self, db, app_label, model_name=None, **hints):
        if db == 'banco_teste':
            return app_label == 'core'
        return None
