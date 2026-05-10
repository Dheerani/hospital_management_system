from django.db import models
from patients.models import Patient
from doctors.models import Doctor


class Prescription(models.Model):

    patient = models.ForeignKey(
        Patient,
        on_delete=models.CASCADE
    )

    doctor = models.ForeignKey(
        Doctor,
        on_delete=models.CASCADE
    )

    medicine = models.CharField(max_length=200)

    dosage = models.CharField(max_length=200)

    instructions = models.TextField()

    date = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.patient.name} - {self.medicine}"