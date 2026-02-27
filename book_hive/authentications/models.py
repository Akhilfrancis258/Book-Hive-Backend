from django.db import models

from django.contrib.auth.models import AbstractUser

# Create your models here.

class RoleChoices(models.TextChoices):

    ADMIN = 'admin', 'admin'

    USER = 'user','user'

class Profile(AbstractUser):

    role = models.CharField(max_length=10,choices=RoleChoices.choices)

    class Meta:

        verbose_name = 'profile'

        verbose_name_plural = 'profile'

    def __str__(self):
        
        return self.username