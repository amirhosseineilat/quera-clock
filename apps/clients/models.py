from django.db import models
from apps.workspaces.models import Workspace
from core.models.base import TimestampedModel, SoftDeleteQuerySet, SoftDeleteManager
from django.db.models import Q

# Create your models here.


class ClientQuerySet(SoftDeleteQuerySet):
    def visible_to(self, user):
        return self.filter(
            workspace__memberships__user=user,
            workspace__memberships__is_active=True,
            workspace__memberships__is_deleted=False,
        )


class ClientManager(SoftDeleteManager.from_queryset(ClientQuerySet)):
    pass


class Client(TimestampedModel):
    workspace = models.ForeignKey(
        Workspace, on_delete=models.CASCADE, related_name="clients"
    )
    name = models.CharField(max_length=255)
    email = models.EmailField(null=True, blank=True)
    notes = models.TextField(null=True, blank=True)
    thumbnail = models.ImageField(upload_to="clients/", null=True, blank=True)

    objects = ClientManager()

    class Meta:
        ordering = ["name"]
        constraints = [
            models.UniqueConstraint(
                fields=["name", "workspace"],
                condition=Q(is_deleted=False),
                name="unique_client_name_per_workspace",
            )
        ]

    def __str__(self):
        return self.name
