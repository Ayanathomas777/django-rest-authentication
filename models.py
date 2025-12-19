from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    email = models.EmailField(unique=True)
    ROLE_CHOICES=[
        ('admin','Admin'),
        ('subadmin','Subadmin'),
        ('customer','Customer'),
    ]
    role = models.CharField(max_length=50, choices=ROLE_CHOICES, default='customer')  
    is_active = models.BooleanField(default=True)  

    USERNAME_FIELD = 'username'  
    REQUIRED_FIELDS = ['email', 'role']  
