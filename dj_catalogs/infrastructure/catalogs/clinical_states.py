from django.conf import settings
from django.db import models
from django.utils.translation import gettext_lazy as _

from dj_catalogs.infrastructure.managers import UserOwnedManager
from dj_core_utils.db.models import CoreBaseModel


# ======================================================================
# General state of the pacient
# ======================================================================


class GeneralState(CoreBaseModel):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        null=True,  # ❗ Null = registro global
        blank=True,
        related_name='general_states'
    )
    name = models.CharField(max_length=100)  # Ej. "Consciente", "Alerta", "Orientado", "Somnoliento" # noqa

    objects = UserOwnedManager()

    class Meta:
        app_label = 'dj_catalogs'
        verbose_name = _('Estado general')
        verbose_name_plural = _('Estados generales')

    def __str__(self):
        return _('%(name)s') % {'name': self.name}


class SeverityLevel(CoreBaseModel):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        null=True,  # ❗ Null = registro global
        blank=True,
        related_name='severity_level'
    )
    name = models.CharField(max_length=100)  # Ej. "Leve", "Moderado", "Severo"

    objects = UserOwnedManager()

    class Meta:
        app_label = 'dj_catalogs'
        verbose_name = _('Nivel de severidad')
        verbose_name_plural = _('Niveles de severidad')

    def __str__(self):
        return _('%(name)s') % {'name': self.name}
