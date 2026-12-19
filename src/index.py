
import os
import sys
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent / "core"

sys.path.insert(0, str(PROJECT_DIR))

os.environ.setdefault(
    "DJANGO_SETTINGS_MODULE",
    "core.settings"
)

from django.core.wsgi import get_wsgi_application
from workers import wsgi

application = get_wsgi_application()

Default = wsgi.entrypoint(application)
