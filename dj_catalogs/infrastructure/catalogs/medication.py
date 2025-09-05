
from django.conf import settings
from django.db import models
from django.utils.translation import gettext_lazy as _

from dj_catalogs.infrastructure.managers import UserOwnedManager
from dj_core_utils.db.models import CoreBaseModel

# ======================================================================
# Medication (systems_review)
# ======================================================================


class Medication(CoreBaseModel):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        null=True,  # ❗ Null = registro global
        blank=True,
        related_name='medication'
    )
    name = models.CharField(max_length=100)

    objects = UserOwnedManager()

    class Meta:
        app_label = 'dj_catalogs'
        verbose_name = _("Producto médico")
        verbose_name_plural = _("Productos médicos")

    def __str__(self):
        return _('%(name)s') % {'name': self.name}


class DosageUnit(CoreBaseModel):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        null=True,  # ❗ Null = registro global
        blank=True,
        related_name='dosage_unit'
    )
    name = models.CharField(max_length=20)  # mg, ml, tabletas

    objects = UserOwnedManager()

    class Meta:
        app_label = 'dj_catalogs'
        verbose_name = _("Unidad de la dosis")
        verbose_name_plural = _("Unidad de las dosis")

    def __str__(self):
        return _('%(name)s') % {'name': self.name}


class DosageFrequency(CoreBaseModel):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        null=True,  # ❗ Null = registro global
        blank=True,
        related_name='dosage_frequency'
    )
    name = models.CharField(max_length=100)  # Cada 8h, cada 24h, etc.

    objects = UserOwnedManager()

    class Meta:
        app_label = 'dj_catalogs'
        verbose_name = _("Frecuencia de docificación")
        verbose_name_plural = _("frecuencias de docificación")

    def __str__(self):
        return _('%(name)s') % {'name': self.name}
