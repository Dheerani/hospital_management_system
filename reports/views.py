from django.shortcuts import render, redirect, get_object_or_404
from patients.models import Patient
from doctors.models import Doctor
from appointments.models import Appointment
from prescriptions.models import Prescription
from .models import Report
from django.contrib.auth.decorators import login_required



def home(request):
    reports = Report.objects.all().order_by('-id')
    return render(request, 'home.html', {
        'reports': reports
    })


@login_required
def report_dashboard(request):

    context = {
        'total_patients': Patient.objects.count(),
        'total_doctors': Doctor.objects.count(),
        'total_appointments': Appointment.objects.count(),
        'total_prescriptions': Prescription.objects.count(),
        'admitted_patients': Patient.objects.filter(admitted=True).count(),
    }

    return render(request, 'report_dashboard.html', context)


@login_required
def report_list(request):

    reports = Report.objects.all().order_by('-id')

    return render(request, 'report_list.html', {
        'reports': reports
    })

@login_required
def add_report(request):

    patients = Patient.objects.all()
    doctors = Doctor.objects.all()

    if request.method == "POST":

        Report.objects.create(
            patient_id=request.POST.get('patient'),
            doctor_id=request.POST.get('doctor'),
            report_type=request.POST.get('report_type'),
            description=request.POST.get('description'),
            status=request.POST.get('status')
        )

        return redirect('report_list')

    return render(request, 'add_report.html', {
        'patients': patients,
        'doctors': doctors
    })


@login_required
def view_report(request, id):

    report = get_object_or_404(Report, id=id)

    return render(request, 'view_report.html', {
        'report': report
    })


@login_required
def edit_report(request, id):

    report = get_object_or_404(Report, id=id)
    patients = Patient.objects.all()
    doctors = Doctor.objects.all()

    if request.method == "POST":

        report.patient_id = request.POST.get('patient')
        report.doctor_id = request.POST.get('doctor')
        report.report_type = request.POST.get('report_type')
        report.description = request.POST.get('description')
        report.status = request.POST.get('status')

        report.save()
        return redirect('report_list')

    return render(request, 'edit_report.html', {
        'report': report,
        'patients': patients,
        'doctors': doctors
    })


@login_required
def delete_report(request, id):

    report = get_object_or_404(Report, id=id)
    report.delete()

    return redirect('report_list')