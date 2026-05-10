from django.db import models
from patients.models import Patient
from doctors.models import Doctor

class Billing(models.Model):

    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE)

    amount = models.DecimalField(max_digits=10, decimal_places=2)
    discount = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    payment_status = models.CharField(
        max_length=20,
        choices=[
            ('Paid', 'Paid'),
            ('Pending', 'Pending'),
            ('Cancelled', 'Cancelled'),
        ],
        default='Pending'
    )

    billing_date = models.DateTimeField(auto_now_add=True)

    notes = models.TextField(blank=True, null=True)

    # 📧 Email tracking
    email_sent = models.BooleanField(default=False)
    email_sent_at = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f"{self.patient.name} - {self.amount}"

    @property
    def final_amount(self):
        return self.amount - self.discount