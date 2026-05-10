from django.shortcuts import redirect, render
from django.core.mail import send_mail
from django.conf import settings
from django.contrib import messages
from doctors.models import Doctor
from patients.models import Patient
from django.contrib.auth.decorators import login_required
from .models import Appointment



def add_appointment(request):

    doctors = Doctor.objects.all()
    patients = Patient.objects.all()

    if request.method == "POST":

        doctor_id = request.POST.get("doctor")
        patient_id = request.POST.get("patient")
        date = request.POST.get("date")

        doctor = Doctor.objects.get(id=doctor_id)
        patient = Patient.objects.get(id=patient_id)
        time = request.POST.get("time")

        Appointment.objects.create(
            doctor=doctor,
            patient=patient,
            date=date,
            time=time
        )

        return redirect('appointment_list')

    return render(
        request,
        'add_appointment.html',
        {
            'doctors': doctors,
            'patients': patients
        }
    )

@login_required
def appointment_list(request):
    appointments = Appointment.objects.all()

    return render(
        request,
        'appointment_list.html',
        {'appointments': appointments}
    )



def update_status(request, id, status):

    appt = Appointment.objects.get(id=id)

    appt.status = status
    appt.save()

    patient_email = appt.patient.email

    # CONFIRMED EMAIL
    if status == "Confirmed":

        subject = "Appointment Confirmed"

        message = f"""
Hello {appt.patient.name},

Your appointment has been CONFIRMED.

Doctor: {appt.doctor.name}
Date: {appt.date}
Time: {appt.time}

Thank you.
Hospital Management System
"""

        send_mail(
            subject,
            message,
            settings.EMAIL_HOST_USER,
            [patient_email],
            fail_silently=False,
        )

        messages.success(request, "✅ Appointment confirmed & email sent!")

    # CANCELLED EMAIL
    elif status == "Cancelled":

        subject = "Appointment Cancelled"

        message = f"""
Hello {appt.patient.name},

Your appointment has been CANCELLED.

Doctor: {appt.doctor.name}
Date: {appt.date}
Time: {appt.time}

Please contact hospital for more details.
"""

        send_mail(
            subject,
            message,
            settings.EMAIL_HOST_USER,
            [patient_email],
            fail_silently=False,
        )

        messages.error(request, "❌ Appointment cancelled & email sent!")

    # COMPLETED
    elif status == "Completed":

        messages.info(request, "✔ Appointment completed!")

    return redirect('appointment_list')
