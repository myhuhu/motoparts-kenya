import json
import logging
import os
import cloudinary
import cloudinary.uploader
import cloudinary.api

CLOUDINARY_STORAGE = {
    'CLOUD_NAME': os.getenv('CLOUDINARY_CLOUD_NAME'),
    'API_KEY': os.getenv('CLOUDINARY_API_KEY'),
    'API_SECRET': os.getenv('CLOUDINARY_API_SECRET'),
}

cloudinary.config(
    cloud_name=os.getenv('CLOUDINARY_CLOUD_NAME'),
    api_key=os.getenv('CLOUDINARY_API_KEY'),
    api_secret=os.getenv('CLOUDINARY_API_SECRET'),
    secure=True
)
import pymysql
pymysql.install_as_MySQLdb()
try:
    import dj_database_url
except Exception:
    dj_database_url = None
from datetime import timedelta
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = os.getenv("SECRET_KEY", "insecure-dev-key-change-me")
DEBUG = os.getenv("DEBUG", "True") == "True"
ALLOWED_HOSTS = os.getenv("ALLOWED_HOSTS", "*").split(",")

INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",

    "rest_framework",
    "rest_framework_simplejwt",
    "corsheaders",
    "django_filters",
    "cloudinary",
    "cloudinary_storage",

    "accounts",
    "products",
    "cart",
    "orders",
    "payments",
    "reviews",
    "notifications",
]

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "whitenoise.middleware.WhiteNoiseMiddleware",
    "corsheaders.middleware.CorsMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

ROOT_URLCONF = "config.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.debug",
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]

WSGI_APPLICATION = "config.wsgi.application"
ASGI_APPLICATION = "config.asgi.application"

# Use MySQL in production; SQLite fallback for quick local testing without MySQL installed.
# Railway provides DATABASE_URL; honor it when present.
_database_url = os.getenv("DATABASE_URL", "").strip()
if _database_url and dj_database_url is not None:
    DATABASES = {"default": dj_database_url.parse(_database_url, conn_max_age=600)}
elif os.getenv("USE_SQLITE", "False") == "True":
    DATABASES = {
        "default": {
            "ENGINE": "django.db.backends.sqlite3",
            "NAME": BASE_DIR / "db.sqlite3",
        }
    }
else:
    DATABASES = {
        "default": {
            "ENGINE": "django.db.backends.mysql",
            "NAME": os.getenv("DB_NAME", "motoparts_db"),
            "USER": os.getenv("DB_USER", "root"),
            "PASSWORD": os.getenv("DB_PASSWORD", ""),
            "HOST": os.getenv("DB_HOST", "127.0.0.1"),
            "PORT": os.getenv("DB_PORT", "3306"),
            "OPTIONS": {"charset": "utf8mb4"},
        }
    }

AUTH_USER_MODEL = "accounts.User"

AUTH_PASSWORD_VALIDATORS = [
    {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator"},
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
]

LANGUAGE_CODE = "en-us"
TIME_ZONE = "Africa/Nairobi"
USE_I18N = True
USE_TZ = True

STATIC_URL = "static/"
STATIC_ROOT = BASE_DIR / "staticfiles"
STATICFILES_STORAGE = "whitenoise.storage.CompressedManifestStaticFilesStorage"

MEDIA_URL = "/media/"
MEDIA_ROOT = BASE_DIR / "media"

# Cloudinary (persistent media storage for Railway/production). Set CLOUDINARY_URL
# (cloudinary://api_key:api_secret@cloud_name) in .env to enable; otherwise fall
# back to local filesystem storage.
if os.getenv("CLOUDINARY_URL", "").strip():
    DEFAULT_FILE_STORAGE = "cloudinary_storage.storage.MediaCloudinaryStorage"
    CLOUDINARY_STORAGE = {"CLOUDINARY_URL": os.getenv("CLOUDINARY_URL")}

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

REST_FRAMEWORK = {
    "DEFAULT_AUTHENTICATION_CLASSES": (
        "rest_framework_simplejwt.authentication.JWTAuthentication",
    ),
    "DEFAULT_PERMISSION_CLASSES": (
        "rest_framework.permissions.IsAuthenticatedOrReadOnly",
    ),
    "DEFAULT_FILTER_BACKENDS": (
        "django_filters.rest_framework.DjangoFilterBackend",
        "rest_framework.filters.SearchFilter",
        "rest_framework.filters.OrderingFilter",
    ),
    "DEFAULT_PAGINATION_CLASS": "rest_framework.pagination.PageNumberPagination",
    "PAGE_SIZE": 12,
}

SIMPLE_JWT = {
    "ACCESS_TOKEN_LIFETIME": timedelta(hours=2),
    "REFRESH_TOKEN_LIFETIME": timedelta(days=7),
    "ROTATE_REFRESH_TOKENS": True,
    "AUTH_HEADER_TYPES": ("Bearer",),
}

CORS_ALLOWED_ORIGINS = os.getenv(
    "CORS_ALLOWED_ORIGINS", "http://localhost:5173"
).split(",")
CORS_ALLOW_CREDENTIALS = True

CSRF_TRUSTED_ORIGINS = os.getenv(
    "CSRF_TRUSTED_ORIGINS", "http://localhost:5173"
).split(",")

# --- M-Pesa Daraja settings ---
def _first_env(*names, default=""):
    """Return the first of these environment variables that has a value."""
    for name in names:
        value = os.getenv(name, "").strip()
        if value:
            return value
    return default


# The second name in each pair is what the Railway service's variables are called.
MPESA_CONSUMER_KEY = _first_env("MPESA_CONSUMER_KEY", "Consumer_Key")
MPESA_CONSUMER_SECRET = _first_env("MPESA_CONSUMER_SECRET", "Consumer_Secret")
MPESA_SHORTCODE = _first_env("MPESA_SHORTCODE", "Shortcode_Key", default="174379")
MPESA_PASSKEY = _first_env("MPESA_PASSKEY", "Passkey")
MPESA_CALLBACK_URL = os.getenv("MPESA_CALLBACK_URL", "")
MPESA_ENVIRONMENT = os.getenv("MPESA_ENVIRONMENT", "sandbox")

# Delivery fees per county. Edit these in backend/.env - no code change needed:
#   DELIVERY_FEES_JSON={"Nairobi":300,"Mombasa":200,"Nakuru":300}
#   DEFAULT_DELIVERY_FEE=500
# Any county missing from DELIVERY_FEES_JSON falls back to DEFAULT_DELIVERY_FEE.
DEFAULT_DELIVERY_FEES = {
    "Mombasa": 200,
    "Nairobi": 300,
    "Kisumu": 350,
    "Eldoret": 350,
    "Nakuru": 300,
    "Kiambu": 300,
    "Machakos": 350,
    "Other": 500,
}


def _load_delivery_fees():
    """Read DELIVERY_FEES_JSON from the environment, falling back to the defaults.

    Keys are normalised to Title Case so "nairobi" and "Nairobi" both match.
    """
    raw = os.getenv("DELIVERY_FEES_JSON", "").strip()
    if not raw:
        return dict(DEFAULT_DELIVERY_FEES)
    try:
        parsed = json.loads(raw)
        fees = {
            str(name).strip().title(): int(value)
            for name, value in parsed.items()
            if str(name).strip()
        }
    except (ValueError, TypeError, AttributeError):
        logging.getLogger(__name__).warning(
            "DELIVERY_FEES_JSON is not valid JSON; using built-in defaults."
        )
        return dict(DEFAULT_DELIVERY_FEES)
    if not fees:
        return dict(DEFAULT_DELIVERY_FEES)
    return fees


DELIVERY_FEES = _load_delivery_fees()
DEFAULT_DELIVERY_FEE = int(os.getenv("DEFAULT_DELIVERY_FEE", "500"))

# With DEBUG=False Django logs nothing to the console by default, so a 500 leaves
# no traceback in the deploy logs.
LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,
    "handlers": {"console": {"class": "logging.StreamHandler"}},
    "loggers": {"django.request": {"handlers": ["console"], "level": "ERROR", "propagate": False}},
}
