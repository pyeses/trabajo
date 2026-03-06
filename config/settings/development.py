"""
Settings de DESARROLLO LOCAL — usa SQLite cuando no hay Docker/PostgreSQL disponible.
Para usar PostgreSQL con Docker, cambiar DB_ENGINE en .env o usar el docker-compose.
"""
from .base import *  # noqa: F401, F403
import environ

# Releer env para obtener DB_ENGINE si existe
env = environ.Env()

# ── Modo debug ────────────────────────────────────────────────────────────────
DEBUG = True

# ── Sobreescribir DB por SQLite si no hay PostgreSQL disponible ───────────────
# Para cambiar a PostgreSQL: comentar las líneas de abajo y activar Docker
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',  # noqa: F405
    }
}

# ── Email en desarrollo: imprimir en consola ──────────────────────────────────
EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'

# ── Logging en desarrollo ─────────────────────────────────────────────────────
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
        'django': {
            'handlers': ['console'],
            'level': 'INFO',
            'propagate': False,
        },
    },
}
