from django.conf import settings
from django.db import models
from django.utils.translation import gettext_lazy as _

from dj_catalogs.infrastructure.managers import UserOwnedManager
from dj_core_utils.db.models import CoreBaseModel

# ======================================================================
# Symptoms and systems
# ======================================================================


class Symptom(CoreBaseModel):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        null=True,  # ❗ Null = registro global
        blank=True,
        related_name='symptom'
    )
    name = models.CharField(max_length=100)

    class Meta:
        app_label = 'dj_catalogs'
        verbose_name = _('Sintoma')
        verbose_name_plural = _('Sintomas')

    def __str__(self):
        return _('%(name)s') % {'name': self.name}


class BodySystem(CoreBaseModel):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        null=True,  # ❗ Null = registro global
        blank=True,
        related_name='body_system'
    )
    name = models.CharField(max_length=100)  # Ej. "Cardiovascular", "Digestivo", "Neurológico"

    objects = UserOwnedManager()

    class Meta:
        app_label = 'dj_catalogs'
        verbose_name = _('Sistema')
        verbose_name_plural = _('Sistemas')

    def __str__(self):
        return _('%(name)s') % {'name': self.name}


class SystemSymptom(CoreBaseModel):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        null=True,  # ❗ Null = registro global
        blank=True,
        related_name='system_symptom'
    )
    system = models.ForeignKey(BodySystem, on_delete=models.CASCADE, related_name='symptoms')
    symptom = models.ForeignKey(Symptom, on_delete=models.CASCADE)

    objects = UserOwnedManager()

    class Meta:
        app_label = 'dj_catalogs'
        verbose_name = _('Sintoma del sistema')
        verbose_name_plural = _('Sintomas del sistema')

    def __str__(self):
        return _('%(symptom)s del sistema %(system)s') % {
            'symptom': self.symptom.name,
            'system': self.system.name
        }
