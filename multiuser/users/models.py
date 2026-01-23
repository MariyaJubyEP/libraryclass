from django.db import models
from django .contrib.auth.models import AbstractUser
class CustomUser(AbstractUser):
    phone = models.CharField(max_length=11)
    gender=models.CharField(max_length=11)
    role = models.CharField(max_length=11)

