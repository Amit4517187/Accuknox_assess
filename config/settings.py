SECRET_KEY = "local-assignment-tests"
INSTALLED_APPS = ["exercises"]
DATABASES = {"default": {"ENGINE": "django.db.backends.sqlite3", "NAME": ":memory:"}}
DEFAULT_AUTO_FIELD = "django.db.models.AutoField"
