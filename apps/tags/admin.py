from django.contrib import admin
from core.admins.base import SoftDeleteAdmin
from .models import Tag

# Register your models here.


@admin.register(Tag)
class ProjectAdmin(SoftDeleteAdmin):
    list_display = ["workspace", "name", "color"]
    search_fields = ["name"]
    list_filter = ["workspace"]
    ordering = ["-created_at"]
