from django.db import models
from core.models.base import TimestampedModel, SoftDeleteQuerySet, SoftDeleteManager
from apps.workspaces.models import Workspace
from django.db.models import Q

# Create your models here.


class TagQuerySet(SoftDeleteQuerySet):
    def visible_to(self, user):
        return self.filter(
            workspace__memberships__is_active=True,
            workspace__memberships__user=user,
            workspace__memberships__is_deleted=False,
        )

    def not_archived(self):
        return self.filter(workspace__projects__is_archived=False)


class TagstManager(SoftDeleteManager.from_queryset(TagQuerySet)):
    pass


class Tag(TimestampedModel):
    workspace = models.ForeignKey(
        Workspace, on_delete=models.CASCADE, related_name="tags"
    )
    name = models.CharField(max_length=120)
    color = models.CharField(max_length=20, default="#64748b")

    class Meta:
        ordering = ["name"]
        constraints = [
            models.UniqueConstraint(
                fields=["name", "workspace"],
                condition=Q(is_deleted=False),
                name="unique_tag_name_per_workspace",
            )
        ]

    objects = TagstManager()

    def __str__(self):
        return self.name
