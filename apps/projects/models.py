from django.db import models
from core.models.base import TimestampedModel, SoftDeleteQuerySet, SoftDeleteManager
from apps.workspaces.models import Workspace
from apps.clients.models import Client
from django.core.exceptions import ValidationError
from django.db.models import Q

# Create your models here.


class ProjectQuerySet(SoftDeleteQuerySet):
    def visible_to(self, user):
        return self.filter(
            workspace__memberships__user=user,
            workspace__memberships__is_active=True,
            workspace__memberships__is_deleted=False,
        )

    def not_archived(self):
        return self.filter(is_archived=False)


class ProjectManager(SoftDeleteManager.from_queryset(ProjectQuerySet)):
    pass


class Project(TimestampedModel):
    workspace = models.ForeignKey(
        Workspace, on_delete=models.CASCADE, related_name="projects"
    )
    client = models.ForeignKey(
        Client,
        on_delete=models.SET_NULL,
        related_name="projects",
        null=True,
        blank=True,
    )
    name = models.CharField(max_length=255)
    color = models.CharField(max_length=20, default="#2563eb")
    description = models.TextField(null=True, blank=True)
    thumbnail = models.ImageField(upload_to="projects/", null=True, blank=True)
    is_archived = models.BooleanField(default=False)

    objects = ProjectManager()

    class Meta:
        ordering = ["name"]
        constraints = [
            models.UniqueConstraint(
                fields=["name", "workspace"],
                condition=Q(is_deleted=False),
                name="unique_project_name_per_workspace",
            )
        ]

    def clean(self):
        if self.client.workspace != self.workspace:
            raise ValidationError("Client must belong to the same workspace.")
        return super().clean()

    def __str__(self):
        return self.name
