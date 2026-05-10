from django.db import models

class Patient(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    gender = models.CharField(max_length=10)
    phone = models.CharField(max_length=20)
    address = models.TextField()
    disease = models.CharField(max_length=100)
    admitted = models.BooleanField(default=False)
    blood_group = models.CharField(max_length=5, default="O+")
    emergency_contact = models.CharField(max_length=20, null=True, blank=True)
    admission_reason = models.CharField(max_length=200, null=True, blank=True)
    email = models.EmailField(blank=True, null= True)

    # optional image (profile)
    image = models.ImageField(upload_to='patients/', null=True, blank=True)

    def __str__(self):
        return self.name
