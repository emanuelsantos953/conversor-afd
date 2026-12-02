import os
from pathlib import Path

# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent

# Carregamento seguro de variáveis de ambiente a partir de .env local (chmod 600, fora do Git)
_env_file = BASE_DIR / '.env'
if _env_file.exists():
    with open(_env_file, 'r', encoding='utf-8') as _f:
        for _line in _f:
            _line = _line.strip()
            if not _line or _line.startswith('#') or '=' not in _line:
                continue
            _k, _v = _line.split('=', 1)
            os.environ.setdefault(_k.strip(), _v.strip().strip('"').strip("'"))

# SECURITY: Chave criptográfica obrigatoriamente externa ao código-fonte
SECRET_KEY = os.environ.get('DJANGO_SECRET_KEY')
if not SECRET_KEY:
    raise RuntimeError("DJANGO_SECRET_KEY não configurada no ambiente ou arquivo .env.")

# Chave Fernet para criptografia em repouso do token SIP na sessão
SESSION_ENCRYPTION_KEY = os.environ.get('SESSION_ENCRYPTION_KEY')
if not SESSION_ENCRYPTION_KEY:
    raise RuntimeError("SESSION_ENCRYPTION_KEY não configurada no ambiente ou arquivo .env.")

# SEGURANÇA: DEBUG desligado para produção
DEBUG = False

# Apenas hosts autorizados (sem wildcard '*')
ALLOWED_HOSTS = [
    'sistemasweb.taquarituba.sp.gov.br',
    '192.168.0.9',
    '45.163.40.74',
    'localhost',
    '127.0.0.1',
]

# Adicionamos origens confiáveis para que o Django aceite requisições (como o login) de acessos externos
CSRF_TRUSTED_ORIGINS = [
    'https://sistemasweb.taquarituba.sp.gov.br:9445',
    'https://sistemasweb.taquarituba.sp.gov.br',
    'http://sistemasweb.taquarituba.sp.gov.br:9445',
    'http://sistemasweb.taquarituba.sp.gov.br',
    'https://192.168.0.9:9445',
    'http://192.168.0.9:9445',
    'https://192.168.0.9',
    'http://192.168.0.9',
    'https://45.163.40.74:9445',
    'http://45.163.40.74:9445',
    'https://45.163.40.74',
    'http://45.163.40.74',
    'https://localhost:9445',
    'http://localhost:9445',
    'https://127.0.0.1:9445',
    'http://127.0.0.1:9445',
    'http://192.168.0.9:9447',
    'https://192.168.0.9:9447',
    'http://192.168.0.9:9448',
    'https://192.168.0.9:9448',
]

# Informa ao Django que ele está atrás do Nginx com SSL
SECURE_PROXY_SSL_HEADER = ('HTTP_X_FORWARDED_PROTO', 'https')


# Application definition

INSTALLED_APPS = [
    'daphne',
    'core',
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'core.roteador_teste.UsuarioMiddleware', # Roteador de Teste
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

X_FRAME_OPTIONS = 'DENY'
SECURE_CONTENT_TYPE_NOSNIFF = True
SECURE_REFERRER_POLICY = 'same-origin'

# Endurecimento de Sessão e Cookies
_SECURE_COOKIES = os.environ.get('DJANGO_SECURE_COOKIES', '1') == '1'
SESSION_COOKIE_SECURE = _SECURE_COOKIES
CSRF_COOKIE_SECURE = _SECURE_COOKIES
SESSION_COOKIE_HTTPONLY = True
CSRF_COOKIE_HTTPONLY = False  # Necessário apenas se JS ler cookie; forms usam {% csrf_token %}
SESSION_COOKIE_SAMESITE = 'Lax'
CSRF_COOKIE_SAMESITE = 'Lax'
SESSION_COOKIE_AGE = 14400  # 4 horas de inatividade máxima
SESSION_SAVE_EVERY_REQUEST = True
SESSION_EXPIRE_AT_BROWSER_CLOSE = True

# Limites seguros de upload na aplicação (20 MB)
DATA_UPLOAD_MAX_MEMORY_SIZE = 20 * 1024 * 1024
FILE_UPLOAD_MAX_MEMORY_SIZE = 20 * 1024 * 1024

# Cache local para Rate Limiting de autenticação
CACHES = {
    'default': {
        'BACKEND': 'django.core.cache.backends.locmem.LocMemCache',
        'LOCATION': 'conversor-afd-security-cache',
    }
}

ROOT_URLCONF = 'configuracao.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'configuracao.wsgi.application'
ASGI_APPLICATION = 'configuracao.asgi.application'

# Database
_DB_USER = os.environ.get('DB_USER', 'adminvm')
_DB_PASSWORD = os.environ.get('DB_PASSWORD')
if not _DB_PASSWORD:
    raise RuntimeError("DB_PASSWORD não configurada no ambiente ou arquivo .env.")
_DB_HOST = os.environ.get('DB_HOST', 'localhost')
_DB_PORT = os.environ.get('DB_PORT', '3306')

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': os.environ.get('DB_NAME', 'conversor_afd_db'),
        'USER': _DB_USER,
        'PASSWORD': _DB_PASSWORD,
        'HOST': _DB_HOST,
        'PORT': _DB_PORT,
    },
    'banco_teste': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': os.environ.get('DB_TESTE_NAME', 'conversor_afd_teste_db'),
        'USER': _DB_USER,
        'PASSWORD': _DB_PASSWORD,
        'HOST': _DB_HOST,
        'PORT': _DB_PORT,
    }
}

DATABASE_ROUTERS = ['core.roteador_teste.RoteadorApresentacao']


# Password validation
AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]


# Internationalization
LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'America/Sao_Paulo'
USE_I18N = True
USE_TZ = True


# Arquivos Estáticos (CSS, JavaScript, Images)
STATIC_URL = 'static/'
# Pasta onde o Django vai reunir todos os arquivos estáticos para o Nginx usar
STATIC_ROOT = BASE_DIR / 'staticfiles'

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

LOGIN_REDIRECT_URL = '/'
LOGIN_URL = '/login/'

# Configurações de Autenticação e Integração Fiorilli (SIPWebservices)
# TODO(security): Migrar FIORILLI_API_BASE_URL para HTTPS assim que o servidor SIP Fiorilli suportar TLS.
FIORILLI_API_BASE_URL = os.environ.get(
    'FIORILLI_API_BASE_URL',
    'http://taquaritubasp4.dcfiorilli.com.br:8080/sipwebservices/api'
)
FIORILLI_ENTIDADE_CODIGO = os.environ.get('FIORILLI_ENTIDADE_CODIGO', '001')
FIORILLI_API_TIMEOUT = 20

AUTHENTICATION_BACKENDS = [
    'core.fiorilli_auth.FiorilliBackend',
    'django.contrib.auth.backends.ModelBackend',
]

LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'handlers': {
        'console': {
            'class': 'logging.StreamHandler',
        },
    },
    'root': {
        'handlers': ['console'],
        'level': 'INFO',
    },
    'loggers': {
        'django.request': {
            'handlers': ['console'],
            'level': 'ERROR',
            'propagate': False,
        },
        'django.server': {
            'handlers': ['console'],
            'level': 'ERROR',
            'propagate': False,
        },
    },
}