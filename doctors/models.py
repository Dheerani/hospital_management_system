from django.db import models

class Doctor(models.Model):
    name = models.CharField(max_length=100)
    specialization = models.CharField(max_length=100)
    phone = models.CharField(max_length=20)
    email = models.EmailField(unique=True)
    experience = models.IntegerField(default=0)
    available = models.BooleanField(default=True)

    image = models.ImageField(upload_to='doctors/', null=True, blank=True)

    def __str__(self):
        return self.name