from django.apps import AppConfig
from django.utils.translation import gettext_lazy as _


class DjCatalogsConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'dj_catalogs'
    label = 'dj_catalogs'
    verbose_name = _('Gestión de catálogos')

    def ready(self):
        import dj_catalogs.models  # noqa
