from django.db import models
from apps.workspaces.models import Workspace
from core.models import TimestampedModel
from django.db.models import Q

# Create your models here.


class Client(TimestampedModel):
    workspace = models.ForeignKey(
        Workspace, on_delete=models.CASCADE, related_name="clients"
    )
    name = models.CharField(max_length=255)
    email = models.EmailField(null=True, blank=True)
    notes = models.TextField(null=True, blank=True)
    thumbnail = models.ImageField(upload_to="clients/", null=True, blank=True)

    class Meta:
        ordering = ['name']
        constraints = [
            models.UniqueConstraint(
                fields=['name','workspace'],
                condition=Q(Workspace.objects.filter(is_deleted=False)),
                name='unique_client_name_per_workspace'
            )
        ]

    def __str__(self):
        return self.name