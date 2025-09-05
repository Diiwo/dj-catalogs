from django.db import models
from django.db.models import Q


class UserOwnedManager(models.Manager):
    def for_user(self, user, queryset=None, include_global=True, **filters):
        """
        Returns the user objects, optionally including global and active ones.

        Args:
        user: The authenticated user.
        include_global: Whether to also include objects with user=None.
        active_only: Whether to filter by universal_state='active'.
        **filters: Any additional filters to apply.

        Returns:
        Filtered QuerySet.
        """
        if queryset is None:
            queryset = self.get_queryset()

        if include_global:
            queryset = queryset.filter(Q(user=user) | Q(user__isnull=True))
        else:
            queryset = queryset.filter(user=user)

        if filters:
            queryset = queryset.filter(**filters)

        return queryset
