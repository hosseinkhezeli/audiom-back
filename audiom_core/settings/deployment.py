import sentry_sdk
from sentry_sdk.integrations.celery import CeleryIntegration
from sentry_sdk.integrations.django import DjangoIntegration

from audiom_core.settings.base import *


sentry_sdk.utils.MAX_STRING_LENGTH = env.int("SENTRY_MAX_STRING_LENGTH", 10000)  # type: ignore[attr-defined]
SENTRY_DSN = env.str("SENTRY_DSN")
SENTRY_TRACES_SAMPLE_RATE = env.int("SENTRY_TRACES_SAMPLE_RATE", 0.1)
SENTRY_PROFILES_SAMPLE_RATE = env.int("SENTRY_PROFILES_SAMPLE_RATE", 0.01)
SENTRY_OPTS = {
    "integrations": [CeleryIntegration(), DjangoIntegration()],
    "traces_sample_rate": SENTRY_TRACES_SAMPLE_RATE,
    "profiles_sample_rate": SENTRY_PROFILES_SAMPLE_RATE,
    "environment": env.str("APP_ENV"),
}

MIDDLEWARE = (
    ['django_prometheus.middleware.PrometheusBeforeMiddleware']
    + MIDDLEWARE
    + ['django_prometheus.middleware.PrometheusAfterMiddleware',]
)

PROMETHEUS_METRIC_NAMESPACE = "audiom_core_" + env.str("APP_ENV")