from django.contrib import admin
from core.admins.base import SoftDeleteAdmin
from .models import Workspace, WorkspaceMembership
from unfold.admin import TabularInline

# Register your models here.


class WorkspaceMembershipInline(TabularInline):
    extra = 1
    model = WorkspaceMembership


@admin.register(Workspace)
class WorkSpaceAdmin(SoftDeleteAdmin):
    list_display = ["name", "owner", "created_at"]
    search_fields = ["name", "owner__mobile"]
    list_filter = ["created_at"]
    ordering = ["name"]
    inlines = [WorkspaceMembershipInline]


@admin.register(WorkspaceMembership)
class WorkSpaceAdmin(SoftDeleteAdmin):
    list_display = ["user", "workspace", "role", "is_active", "joined_at"]
    search_fields = ["workspace__name", "user__mobile"]
    list_filter = ["role", "is_active", "joined_at"]
