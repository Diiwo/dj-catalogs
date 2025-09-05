from django.conf import settings
from django.db import models
from django.utils.translation import gettext_lazy as _

from dj_catalogs.infrastructure.managers import UserOwnedManager
from dj_core_utils.db.models import CoreBaseModel

# ======================================================================
# Diagnosis and antecedent
# ======================================================================


class DiagnosisType(CoreBaseModel):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        null=True,  # ❗ Null = registro global
        blank=True,
        related_name='diagnosis_type'
    )
    name = models.CharField(max_length=100)  # Ej. "Presuntivo", "Definitivo", "Diferencial"

    objects = UserOwnedManager()

    class Meta:
        app_label = 'dj_catalogs'
        verbose_name = _('Tipo de diagnostico')
        verbose_name_plural = _('Tipos de diagnosticos')

    def __str__(self):
        return _('%(name)s') % {'name': self.name}


class AntecedentCategory(CoreBaseModel):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        null=True,  # ❗ Null = registro global
        blank=True,
        related_name='antecedent_category'
    )
    name = models.CharField(max_length=100)  # "Personales", "Familiares", "Quirúrgicos", "Obstétricos" # noqa

    objects = UserOwnedManager()

    class Meta:
        app_label = 'dj_catalogs'
        verbose_name = _('Categoría de antecedentes')
        verbose_name_plural = _('Categorías de antecedentes')

    def __str__(self):
        return _('%(name)s') % {'name': self.name}


class Antecedent(CoreBaseModel):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        null=True,  # ❗ Null = registro global
        blank=True,
        related_name='antecedent'
    )
    name = models.CharField(max_length=100)
    category = models.ForeignKey(AntecedentCategory, on_delete=models.CASCADE)

    objects = UserOwnedManager()

    class Meta:
        app_label = 'dj_catalogs'
        verbose_name = _('Antecedente')
        verbose_name_plural = _('Antecedentes')

    def __str__(self):
        return _('%(name)s') % {'name': self.name}
