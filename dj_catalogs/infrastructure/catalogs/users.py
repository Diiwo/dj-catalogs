from django.db import models
from django.utils.translation import gettext_lazy as _

from dj_core_utils.db.models import CoreBaseModel


# ======================================================================
# Catalogs for users
# ======================================================================

class Specialty(CoreBaseModel):
    name = models.CharField(max_length=100, unique=True)

    class Meta:
        app_label = 'dj_catalogs'
        verbose_name = _('Especialidad médica')
        verbose_name_plural = _('Especialidades médicas')

    def __str__(self):
        return _('%(name)s') % {'name': self.name}
