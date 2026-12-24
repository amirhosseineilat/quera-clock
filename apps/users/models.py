from django.contrib.auth.models import (
    AbstractBaseUser,
    BaseUserManager,
    PermissionsMixin,
)
from django.db import models
from django.conf import settings


class UserManager(BaseUserManager):
    def _create_user(self, mobile, password, **extra_fields):
        if not mobile:
            raise ValueError("mobile field can't be empty")
        
        user = self.model(mobile=mobile, **extra_fields)
        user.set_password(password)
        user.save()

        return user
    
    def create_user(self, mobile, password=None, **extra_fields):
        extra_fields.setdefault("is_staff", False)
        extra_fields.setdefault("is_superuser", False)

        if extra_fields.get("is_staff") is not False:
            raise ValueError("Superuser must have is_staff=False.")
        if extra_fields.get("is_superuser") is not False:
            raise ValueError("Superuser must have is_superuser=False.")

        return self._create_user(mobile, password, **extra_fields)
        
    def create_superuser(self, mobile, password, **extra_fields):
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)

        if extra_fields.get("is_staff") is not True:
            raise ValueError("Superuser must have is_staff=True.")
        if extra_fields.get("is_superuser") is not True:
            raise ValueError("Superuser must have is_superuser=True.")

        return self._create_user(mobile, password, **extra_fields)


class  User(AbstractBaseUser, PermissionsMixin):
    mobile = models.CharField(max_length=20,unique=True)
    email = models.EmailField(null=True, blank=True)
    first_name = models.CharField(max_length=150,null=True, blank=True)
    last_name = models.CharField(max_length=150,null=True, blank=True)
    description = models.TextField(null=True, blank=True)
    birth_date = models.DateField(null=True, blank=True)
    profile_picture = models.ImageField(upload_to="profiles/", null=True, blank=True)
    is_staff = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    date_joined = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["first_name", "last_name", "mobile"]

    USERNAME_FIELD = 'mobile'
    REQUIRED_FIELDS = []

    objects = UserManager()

    @property
    def full_name(self):
        if self.first_name and self.last_name:
            return f"{self.first_name.strip()} {self.last_name.strip()}"
        return self.mobile

    def __str__(self):
        return self.full_name
