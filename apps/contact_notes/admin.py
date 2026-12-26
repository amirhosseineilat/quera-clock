from django.contrib import admin
from .models import ContactNote
from core.admins.base import SoftDeleteAdmin

# Register your models here.


@admin.register(ContactNote)
class ContactNoteAdmin(SoftDeleteAdmin):
    list_display = ["name", "email", "is_reviewed", "created_at"]
    search_fields = ["name", "email", "message"]
    list_filter = ["is_reviewed", "created_at"]
    ordering = ["-created_at"]
