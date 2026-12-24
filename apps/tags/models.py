from django.db import models
from core.models import TimestampedModel
from apps.workspaces.models import Workspace
from django.db.models import Q

# Create your models here.

class Tag(TimestampedModel):
    workspace = models.ForeignKey(
        Workspace, on_delete=models.CASCADE, related_name="projects"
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

    def __str__(self):
        return self.name        
