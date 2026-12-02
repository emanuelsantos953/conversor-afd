"""
URL configuration for configuracao project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from django.shortcuts import redirect

# Restringe o Django Admin exclusivamente ao administrador master ('emanuel.santos')
# e redireciona o login do /admin/ para o login com rate limiting da aplicação.
def _somente_master_admin(request):
    user = getattr(request, 'user', None)
    return bool(
        user
        and user.is_authenticated
        and user.is_active
        and user.is_superuser
        and user.username.strip().lower() == 'emanuel.santos'
    )

admin.site.has_permission = _somente_master_admin

urlpatterns = [
    path('admin/login/', lambda request: redirect('login')),
    path('admin/', admin.site.urls),
    path('', include('core.urls')), # Conecta as URLs do seu app
]
