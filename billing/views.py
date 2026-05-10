from django.core.mail import send_mail
from django.utils.timezone import now
from django.shortcuts import render, redirect, get_object_or_404
from patients.models import Patient
from doctors.models import Doctor
from .models import Billing
from django.contrib.auth.decorators import login_required


from django.http import HttpResponse
from django.conf import settings
import os
from reportlab.pdfgen import canvas


@login_required
def download_billing(request, id):
    billing = get_object_or_404(Billing, id=id)


    if billing.payment_status != "Paid":
        return HttpResponse("Invoice can only be downloaded after payment is completed.")

    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename="invoice_{billing.id}.pdf"'

    p = canvas.Canvas(response)


    logo_path = os.path.join(settings.BASE_DIR, "static/images/h1.png")

    if os.path.exists(logo_path):
        p.drawImage(logo_path, 40, 750, width=70, height=70)


    p.setFont("Helvetica-Bold", 18)
    p.drawString(150, 800, "HOSPITAL INVOICE")

    p.setFont("Helvetica", 10)
    p.drawString(150, 780, "Professional Medical Billing System")

    p.line(40, 740, 550, 740)


    p.setFont("Helvetica", 12)

    final_amount = billing.amount - billing.discount

    p.drawString(50, 700, f"Invoice ID: INV-{billing.id}")
    p.drawString(50, 680, f"Patient: {billing.patient.name}")
    p.drawString(50, 660, f"Doctor: Dr. {billing.doctor.name}")

    p.drawString(50, 640, f"Amount: ₹ {billing.amount}")
    p.drawString(50, 620, f"Discount: ₹ {billing.discount}")

    # FINAL AMOUNT
    p.setFont("Helvetica-Bold", 13)
    p.drawString(50, 600, f"Final Amount: ₹ {final_amount}")

    p.setFont("Helvetica", 12)
    p.drawString(50, 580, f"Status: {billing.payment_status}")
    p.drawString(50, 560, f"Date: {billing.billing_date.strftime('%d-%m-%Y %H:%M')}")


    p.setFont("Helvetica-Oblique", 10)
    p.drawString(50, 520, "This is a system generated invoice.")
    p.drawString(50, 500, "Thank you for choosing our hospital!")

    p.showPage()
    p.save()

    return response


@login_required
def view_billing(request, id):
    billing = get_object_or_404(Billing, id=id)
    return render(request, 'view_billing.html', {'billing': billing})

@login_required
def billing_list(request):
    billings = Billing.objects.all()
    return render(request, 'billing_list.html', {
        'billings': billings
    })



def send_billing_email(billing):

    # FINAL AMOUNT
    final_amount = float(billing.amount) - float(billing.discount)

    subject = f"Hospital Invoice - {billing.patient.name}"

    message = f"""
Hello {billing.patient.name},

Your billing details:

Doctor: Dr. {billing.doctor.name}

Original Amount: {billing.amount}

Discount: {billing.discount}

Final Amount: {final_amount}

Payment Status: {billing.payment_status}

Billing Date: {billing.billing_date.strftime('%d %B %Y %I:%M %p')}

Thank you for choosing our hospital.

Regards,
Hospital Management System
"""

    send_mail(
        subject,
        message,
        'dheeranilokesh@gmail.com',
        [billing.patient.email],
        fail_silently=False,
    )

    # UPDATE EMAIL STATUS
    billing.email_sent = True
    billing.email_sent_at = now()
    billing.save()
    

@login_required
def add_billing(request):

    patients = Patient.objects.all()
    doctors = Doctor.objects.all()

    if request.method == "POST":

        billing = Billing.objects.create(
            patient_id=request.POST['patient'],
            doctor_id=request.POST['doctor'],
            amount=request.POST['amount'],
            discount=request.POST['discount'],
            payment_status=request.POST['payment_status'],
            notes=request.POST.get('notes', '')
        )

        # Send billing email
        send_billing_email(billing)

        return redirect('billing_list')

    return render(request, 'add_billing.html', {
        'patients': patients,
        'doctors': doctors
    })
    
    
@login_required
def delete_billing(request, id):
    bill = get_object_or_404(Billing, id=id)
    bill.delete()
    return redirect('billing_list')



@login_required
def edit_billing(request, id):

    bill = get_object_or_404(Billing, id=id)

    patients = Patient.objects.all()
    doctors = Doctor.objects.all()

    if request.method == "POST":

        bill.patient_id = request.POST['patient']
        bill.doctor_id = request.POST['doctor']
        bill.amount = request.POST['amount']
        bill.discount = request.POST['discount']
        bill.payment_status = request.POST['payment_status']

        bill.save()

        return redirect('billing_list')

    return render(request, 'edit_billing.html', {
        'bill': bill,
        'patients': patients,
        'doctors': doctors
    })