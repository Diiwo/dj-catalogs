from django.conf import settings
from django.db import models
from django.utils.translation import gettext_lazy as _

from dj_catalogs.infrastructure.managers import UserOwnedManager
from dj_core_utils.db.models import CoreBaseModel


# ======================================================================
# Procedures
# ======================================================================


class ProcedureCategory(CoreBaseModel):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        null=True,  # ❗ Null = registro global
        blank=True,
        related_name='procedure_category'
    )
    name = models.CharField(max_length=100, unique=True)  # Ej. "Medicina estética", "Dermatología", "Ginecología estética" # noqa
    description = models.TextField(blank=True)

    objects = UserOwnedManager()

    class Meta:
        app_label = 'dj_catalogs'
        verbose_name = _('Categoría de procedimiento')
        verbose_name_plural = _('Categorías de procedimiento')

    def __str__(self):
        return _('%(name)s') % {'name': self.name}


class Procedure(CoreBaseModel):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        null=True,  # ❗ Null = registro global
        blank=True,
        related_name='procedure'
    )
    name = models.CharField(max_length=100, unique=True)
    category = models.ForeignKey(
        ProcedureCategory,
        on_delete=models.CASCADE,
        related_name='procedures'
    )
    description = models.TextField(blank=True)

    objects = UserOwnedManager()

    class Meta:
        app_label = 'dj_catalogs'
        verbose_name = _('Procedimiento médico')
        verbose_name_plural = _('Procedimientos médicos')

    def __str__(self):
        return _('%(name)s') % {'name': self.name}


class ProcedureConsent(CoreBaseModel):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        null=True,  # ❗ Null = registro global
        blank=True,
        related_name='procedure_consent'
    )
    procedure = models.ForeignKey(Procedure, on_delete=models.CASCADE, related_name='consents')
    title = models.CharField(max_length=255)
    content = models.TextField()

    objects = UserOwnedManager()

    class Meta:
        app_label = 'dj_catalogs'
        verbose_name = _('Consentimiento informado')
        verbose_name_plural = _('Consentimientos informados')

    def __str__(self):
        return _('Consentimiento para %(procedure)s') % {'procedure': self.procedure}
