from django.db import models
from doctors.models import Doctor
from patients.models import Patient

# models.py

class Report(models.Model):

    STATUS_CHOICES = (
        ('Pending', 'Pending'),
        ('Completed', 'Completed'),
    )

    patient = models.ForeignKey(
        Patient,
        on_delete=models.CASCADE
    )

    doctor = models.ForeignKey(
        Doctor,
        on_delete=models.CASCADE
    )

    report_type = models.CharField(
        max_length=200
    )

    description = models.TextField()

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Pending'
    )

    date = models.DateField(
        auto_now_add=True
    )

    def __str__(self):
        return f"{self.patient.name} - {self.report_type}"
