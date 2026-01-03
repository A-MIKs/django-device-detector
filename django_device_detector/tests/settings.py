from os import path

import django

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": ":memory:",
    },
}

INSTALLED_APPS = ["django_device_detector"]

MIDDLEWARE = [
        "django_device_detector.middleware.DeviceDetectorMiddleware",
    ]

ROOT_URLCONF = "django_device_detector.tests.urls"

CACHES = {
    "default": {
        "BACKEND": "django.core.cache.backends.locmem.LocMemCache",
        "TIMEOUT": 60,
        "LOCATION": "default-location",
    },
    "test": {
        "BACKEND": "django.core.cache.backends.locmem.LocMemCache",
        "TIMEOUT": 60,
        "LOCATION": "test-location",
    },
}
TEMPLATES = [
        {
            "BACKEND": "django.template.backends.django.DjangoTemplates",
            "DIRS": [
                path.join(path.dirname(__file__), "templates"),
            ],
        },
    ]

SECRET_KEY = "foobarbaz"
