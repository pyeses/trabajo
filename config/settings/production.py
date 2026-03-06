"""
Settings de PRODUCCIÓN — activo cuando DJANGO_SETTINGS_MODULE=config.settings.production
Usar en el servidor LAN con Gunicorn + Nginx (Hito 5.1)
"""
from .base import *  # noqa: F401, F403

# ── Seguridad de producción ───────────────────────────────────────────────────
DEBUG = False

# ALLOWED_HOSTS se lee desde .env — debe contener la IP del servidor LAN
# Ejemplo en .env: ALLOWED_HOSTS=192.168.1.100,localhost

# ── HTTPS (activar cuando se configure SSL) ───────────────────────────────────
# SECURE_SSL_REDIRECT = True
# SECURE_HSTS_SECONDS = 31536000
# SECURE_HSTS_INCLUDE_SUBDOMAINS = True
# SESSION_COOKIE_SECURE = True
# CSRF_COOKIE_SECURE = True

# ── Protección adicional ──────────────────────────────────────────────────────
SECURE_BROWSER_XSS_FILTER = True
SECURE_CONTENT_TYPE_NOSNIFF = True
X_FRAME_OPTIONS = 'DENY'

# ── Logging en producción (a archivo) ────────────────────────────────────────
LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'formatters': {
        'verbose': {
            'format': '{levelname} {asctime} {module} {message}',
            'style': '{',
        },
    },
    'handlers': {
        'file': {
            'class': 'logging.FileHandler',
            'filename': '/app/logs/tpv.log',
            'formatter': 'verbose',
        },
        'console': {
            'class': 'logging.StreamHandler',
            'formatter': 'verbose',
        },
    },
    'root': {
        'handlers': ['console', 'file'],
        'level': 'WARNING',
    },
}

# ── Email en producción ───────────────────────────────────────────────────────
# Configurar con SMTP real si se necesita envío de correos
EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'
