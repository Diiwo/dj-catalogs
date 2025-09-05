from django.conf import settings
from django.db import models
from django.utils.translation import gettext_lazy as _

from dj_catalogs.infrastructure.managers import UserOwnedManager
from dj_core_utils.db.models import CoreBaseModel

# ======================================================================
# Medical consultation
# ======================================================================


class ReasonForConsultation(CoreBaseModel):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        null=True,  # ❗ Null = registro global
        blank=True,
        related_name='reason_for_consultation'
    )
    name = models.CharField(max_length=255)

    objects = UserOwnedManager()

    class Meta:
        app_label = 'dj_catalogs'
        verbose_name = _("Rason de consulta")
        verbose_name_plural = _("Rasones de consultas")

    def __str__(self):
        return _('%(name)s') % {'name': self.name}


class AppointmentType(CoreBaseModel):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        null=True,  # ❗ Null = registro global
        blank=True,
        related_name='appointment_type'
    )
    name = models.CharField(max_length=100)  # Ej. Consulta general, revisión, postoperatorio, valoración, procedimiento # noqa

    objects = UserOwnedManager()

    class Meta:
        app_label = 'dj_catalogs'
        verbose_name = _('Tipo de cita')
        verbose_name_plural = _('Tipos de cita')

    def __str__(self):
        return _('%(name)s') % {'name': self.name}
