from django.shortcuts import render, redirect, get_object_or_404
from .models import Patient
from django.contrib.auth.decorators import login_required


# LIST
@login_required
def patient_list(request):
    patients = Patient.objects.all()
    return render(request, 'patient_list.html', {'patients': patients})


# ADD
@login_required
def add_patient(request):
    if request.method == "POST":

        Patient.objects.create(
            name=request.POST['name'],
            age=request.POST['age'],
            gender=request.POST['gender'],
            phone=request.POST['phone'],
            address=request.POST['address'],
            disease=request.POST['disease'],
            admitted=True if request.POST.get('admitted') == 'True' else False,
            image=request.FILES.get('image'),
            blood_group=request.POST['blood_group'],
            emergency_contact=request.POST['emergency_contact'],
            admission_reason=request.POST['admission_reason'],
            email=request.POST.get('email'), 
        )

        return redirect('patient_list')

    return render(request, 'add_patient.html')


# EDIT
@login_required
def edit_patient(request, id):
    patient = Patient.objects.get(id=id)

    if request.method == "POST":

        patient.name = request.POST['name']
        patient.age = request.POST['age']
        patient.gender = request.POST['gender']
        patient.phone = request.POST['phone']
        patient.address = request.POST['address']
        patient.disease = request.POST['disease']
        patient.email = request.POST.get('email')

      
        patient.admitted = True if request.POST.get('admitted') == 'on' else False

        if request.FILES.get('image'):
            patient.image = request.FILES['image']

        patient.save()

        return redirect('patient_list')

    return render(request, 'edit_patient.html', {'patient': patient})


# DELETE
@login_required
def delete_patient(request, id):
    patient = get_object_or_404(Patient, id=id)
    patient.delete()
    return redirect('patient_list')


@login_required
def toggle_admission(request, id):
    patient = Patient.objects.get(id=id)
    patient.admitted = not patient.admitted
    patient.save()
    return redirect('patient_list')


@login_required
def patient_profile(request, id):
    patient = Patient.objects.get(id=id)
    return render(request, 'patient_profile.html', {'patient': patient})