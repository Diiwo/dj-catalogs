from django.conf import settings
from django.db import models
from django.utils.translation import gettext_lazy as _

from dj_catalogs.infrastructure.managers import UserOwnedManager
from dj_core_utils.db.models import CoreBaseModel
from dj_catalogs.infrastructure.catalogs.procedures import Procedure


class MedicalProduct(CoreBaseModel):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        null=True,  # ❗ Null = registro global
        blank=True,
        related_name='medical_product'
    )
    name = models.CharField(max_length=100)
    brand = models.CharField(max_length=100, blank=True)
    presentation = models.CharField(max_length=100, blank=True)  # Ej. 100U, 1 ml, etc.
    procedure = models.ForeignKey(Procedure, on_delete=models.CASCADE, related_name='products')

    objects = UserOwnedManager()

    class Meta:
        app_label = 'dj_catalogs'
        verbose_name = _("Producto médico")
        verbose_name_plural = _("Productos médicos")

    def __str__(self):
        if self.brand:
            return _("%(name)s (%(brand)s)") % {
                'name': self.name,
                'brand': self.brand
            }
        return _('%(name)s') % {'name': self.name}
