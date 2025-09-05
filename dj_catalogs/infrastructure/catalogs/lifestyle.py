from django.conf import settings
from django.db import models
from django.utils.translation import gettext_lazy as _

from dj_catalogs.infrastructure.managers import UserOwnedManager
from dj_core_utils.db.models import CoreBaseModel

# ======================================================================
# Life Style
# ======================================================================


class Habit(CoreBaseModel):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        null=True,  # ❗ Null = registro global
        blank=True,
        related_name='habit'
    )
    name = models.CharField(max_length=100)

    objects = UserOwnedManager()

    class Meta:
        app_label = 'dj_catalogs'
        verbose_name = _('Habito')
        verbose_name_plural = _('Habitos')

    def __str__(self):
        return _('%(name)s') % {'name': self.name}


class Allergy(CoreBaseModel):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        null=True,  # ❗ Null = registro global
        blank=True,
        related_name='allergy'
    )
    name = models.CharField(max_length=100)

    class Meta:
        app_label = 'dj_catalogs'
        verbose_name = _('Alergia')
        verbose_name_plural = _('alergias')

    def __str__(self):
        return _('%(name)s') % {'name': self.name}
