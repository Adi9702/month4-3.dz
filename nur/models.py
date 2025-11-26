from django.db import models

class Settings(models.Model):
    title = models.CharField(max_length=255)
    descriptions = models.TextField()
    phone = models.CharField(max_length=50)
    email = models.EmailField()
    address = models.CharField(max_length=255)
    logo = models.ImageField(upload_to='logo/')

# Create your models here.
