from django.shortcuts import render, redirect, get_object_or_404
from .models import Prescription
from django.contrib.auth.decorators import login_required
from patients.models import Patient
from doctors.models import Doctor


# PRESCRIPTION LIST
@login_required
def prescription_list(request):

    prescriptions = Prescription.objects.all().order_by('-id')

    return render(
        request,
        'prescription_list.html',
        {'prescriptions': prescriptions}
    )


# ADD PRESCRIPTION
@login_required
def add_prescription(request):

    patients = Patient.objects.all()
    doctors = Doctor.objects.all()

    if request.method == "POST":

        patient_id = request.POST.get('patient')
        doctor_id = request.POST.get('doctor')

        patient = Patient.objects.get(id=patient_id)
        doctor = Doctor.objects.get(id=doctor_id)

        Prescription.objects.create(
            patient=patient,
            doctor=doctor,
            medicine=request.POST.get('medicine'),
            dosage=request.POST.get('dosage'),
            instructions=request.POST.get('instructions'),
        )

        return redirect('prescription_list')

    return render(
        request,
        'add_prescription.html',
        {
            'patients': patients,
            'doctors': doctors
        }
    )


# DELETE PRESCRIPTION
@login_required
def delete_prescription(request, id):

    prescription = get_object_or_404(
        Prescription,
        id=id
    )

    prescription.delete()

    return redirect('prescription_list')



@login_required
def edit_prescription(request, id):

    # GET prescription by ID
    prescription = get_object_or_404(Prescription, id=id)

    # for dropdowns
    patients = Patient.objects.all()
    doctors = Doctor.objects.all()

    if request.method == "POST":

        # update fields
        prescription.patient_id = request.POST.get('patient')
        prescription.doctor_id = request.POST.get('doctor')
        prescription.medicine = request.POST.get('medicine')
        prescription.dosage = request.POST.get('dosage')
        prescription.date = request.POST.get("date") 
        prescription.notes = request.POST.get('notes')

        prescription.save()

        return redirect('prescription_list')

    context = {
        'prescription': prescription,
        'patients': patients,
        'doctors': doctors,
    }

    return render(request, 'edit_prescription.html', context)
