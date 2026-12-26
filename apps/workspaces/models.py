from django.db import models
from core.models import TimestampedModel
from django.conf import settings
from django.db.models import Q
from core.models.base import SoftDeleteQuerySet, SoftDeleteManager

# Create your models here.


class WorkspaceQuerySet(SoftDeleteQuerySet):
    def visible_to(self, user):
        if user.is_authenticated:
            return self.filter(
                memberships__user=user,
                memberships__is_active=True,
                memberships__is_deleted=False,
            )
        return self.none()


class WorkspaceManager(SoftDeleteManager.from_queryset(WorkspaceQuerySet)):
    pass


class Workspace(TimestampedModel):
    name = models.CharField(max_length=255)
    description = models.TextField(null=True, blank=True)
    thumbnail = models.ImageField(upload_to="workspaces/", null=True, blank=True)
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="owned_workspaces",
    )

    objects = WorkspaceManager()

    class Meta:
        ordering = ("name", "created_at")
        constraints = [
            models.UniqueConstraint(
                fields=["name", "owner"],
                condition=Q(is_deleted=False),
                name="unique_workspace_name_per_owner",
            )
        ]

    def __str__(self):
        return self.name


class WorkspaceMembershipQuerySet(SoftDeleteQuerySet):
    def enabled(self):
        return self.filter(is_active=True, is_deleted=False)

    def for_user(self, user):
        return self.filter(user=user, is_active=True, is_deleted=False)


class WorkspaceMembershipManager(
    SoftDeleteManager.from_queryset(WorkspaceMembershipQuerySet)
):
    pass


class WorkspaceMembership(TimestampedModel):
    class Role(models.TextChoices):
        OWNER = "owner", "Owner"
        ADMIN = "admin", "Admin"
        MEMBER = "member", "Member"

    workspace = models.ForeignKey(
        Workspace, on_delete=models.CASCADE, related_name="memberships"
    )
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="memberships"
    )
    role = models.CharField(max_length=10, choices=Role, default=Role.MEMBER)
    is_active = models.BooleanField(default=True)
    joined_at = models.DateTimeField(auto_now_add=True)

    objects = WorkspaceMembershipManager()

    class Meta:
        ordering = ("workspace__name", "user__mobile")
        constraints = [
            models.UniqueConstraint(
                fields=["workspace", "user"],
                condition=Q(is_deleted=False),
                name="unique_workspace_membership",
            )
        ]

    def __str__(self):
        return f"{self.user} - {self.workspace.name}"
