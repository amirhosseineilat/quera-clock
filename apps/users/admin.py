from django.contrib import admin
from .models import User
from django.contrib.auth.admin import UserAdmin


# Register your models here.
@admin.register(User)
class CustomUserAdmin(UserAdmin):
    list_display = (
        "mobile",
        "email",
        "first_name",
        "last_name",
        "is_active",
        "is_staff",
    )
    search_fields = ["mobile", "email", "first_name", "last_name"]
    list_filter = ["is_active", "is_staff", "is_superuser"]
    ordering = ["mobile"]
    readonly_fields = ["last_login", "date_joined"]

    fieldsets = [
        (None, {"fields": ("mobile", "password")}),
        (
            "Personal info",
            {
                "fields": [
                    "email",
                    "first_name",
                    "last_name",
                    "birth_date",
                    "description",
                    "profile_picture",
                ]
            },
        ),
        (
            "Permissions",
            {
                "fields": [
                    "is_active",
                    "is_staff",
                    "is_superuser",
                    "groups",
                    "user_permissions",
                ]
            },
        ),
        (
            "Important dates",
            {
                "fields": [
                    "last_login",
                    "date_joined",
                ]
            },
        ),
    ]
    add_fieldsets = (
        (
            None,
            {
                "classes": ("wide",),
                "fields": ("mobile", "usable_password", "password1", "password2"),
            },
        ),
    )
    
