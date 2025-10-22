from django.contrib.auth.models import AbstractUser, Group, Permission
from django.db import models

class CustomUser(AbstractUser):
    cnic = models.CharField(max_length=15, blank=True, null=True)
    phone = models.CharField(max_length=20, blank=True, null=True)
    city = models.CharField(max_length=50, blank=True, null=True)

    # Explicitly set related_name to avoid clashes with default User model
    groups = models.ManyToManyField(
        Group,
        related_name='customuser_set',  # important
        blank=True,
        help_text='The groups this user belongs to.'
    )

    user_permissions = models.ManyToManyField(
        Permission,
        related_name='customuser_permissions_set',  # important
        blank=True,
        help_text='Specific permissions for this user.'
    )

    def __str__(self):
        return self.username
