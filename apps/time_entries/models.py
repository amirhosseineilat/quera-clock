from django.db import models
from core.models.base import TimestampedModel
from apps.workspaces.models import Workspace
from apps.projects.models import Project
from apps.tags.models import Tag
from django.conf import settings
from django.utils import timezone
from django.db.models import Q
from django.core.exceptions import ValidationError
from datetime import timedelta
from core.models.base import SoftDeleteQuerySet, SoftDeleteManager

# Create your models here.


class TimeEntryQuerySet(SoftDeleteQuerySet):
    def running(self):
        return self.filter(end_time__isnull=True)

    def visible_to(self,user):
        return self.filter(user=user)

class TimeEntryManager(SoftDeleteManager.from_queryset(TimeEntryQuerySet)):
    pass

class TimeEntry(TimestampedModel):
    workspace = models.ForeignKey(
        Workspace, on_delete=models.CASCADE, related_name="time_entries"
    )
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="time_entries"
    )
    project = models.ForeignKey(
        Project,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="time_entries",
    )
    tags = models.ManyToManyField(Tag, blank=True, related_name="time_entries")
    description = models.TextField(null=True, blank=True)
    start_time = models.DateTimeField(default=timezone.now)
    end_time = models.DateTimeField(null=True, blank=True)
    duration = models.DurationField(null=True, blank=True)
    is_billable = models.BooleanField(default=False)

    objects = TimeEntryManager()

    class Meta:
        verbose_name_plural = "time entries"
        ordering = ["-start_time", "-created_at"]
        constraints = [
            models.UniqueConstraint(
                fields=["workspace", "user"],
                condition=Q(is_deleted=False) & Q(end_time=None),
                name="unique_running_entry_per_user_workspace",
            )
        ]

    @property
    def duration_seconds(self):
        if not self.duration:
            return None
        return self.duration.total_seconds()

    def clean(self):
        if self.project and self.project.workspace != self.workspace:
            raise ValidationError("Project must belong to the same workspace.")
        if self.end_time and self.end_time < self.start_time:
            raise ValidationError("End time must be after start time.")
        return super().clean()

    def save(self, *args, **kwargs):
        if self.start_time and self.end_time:
            duration = self.end_time - self.start_time
            self.duration = max(duration, timedelta(0))
        else:
            self.duration =None
        return super().save(*args, **kwargs)

    def stop(self, ended_at=None):
        self.end_time = ended_at or timezone.now()
        self.full_clean()
        self.save()
        return self

    def __str__(self):
        return f"{self.user} - {self.start_time}"
