import environ
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent
if Path(environ.Path(BASE_DIR) + ".env").exists():
    environ.Env.read_env(environ.Path(BASE_DIR) + ".env")

env = environ.Env()
app_env = env.str("APP_ENV", default="stage")

if app_env == "stage" or app_env == "production":
    from audiom_core.settings.deployment import *
else:
    try:
        from audiom_core.settings.local import *
    except:
        ...