from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    class Roles(models.TextChoices):
        SUPERADMIN = "SUPERADMIN", "Superadmin"
        ADMIN = "ADMIN", "Admin"
        USER = "USER", "User"

    class Categories(models.TextChoices):
        SUPERADMIN = "SUPERADMIN", "Superadmin"
        HR = "HR", "HR"
        FOOD_AND_KITCHEN = "Food and Kitchen", "Food and Kitchen"
        FRONT_OFFICE = "Front Office", "Front Office"
        ROOM_SERVICE = "Room Service", "Room Service"

    role = models.CharField(
        max_length=20,
        choices=Roles.choices,
        default=Roles.USER
    )

    category = models.CharField(
        max_length=50,
        choices=Categories.choices,
        default=Categories.FRONT_OFFICE
    )

    def __str__(self):
        return f"{self.username} ({self.role})"
