from django.shortcuts import render, redirect, get_object_or_404
from .models import Doctor
from django.contrib.auth.decorators import login_required


# LIST
@login_required
def doctor_list(request):
    doctors = Doctor.objects.all()
    return render(request, 'doctor_list.html', {'doctors': doctors})


# ADD
@login_required
def add_doctor(request):
    if request.method == "POST":
        Doctor.objects.create(
            name=request.POST['name'],
            specialization=request.POST['specialization'],
            phone=request.POST['phone'],
            email=request.POST['email'],
            experience=request.POST['experience'],
            image=request.FILES.get('image')  
        )
        return redirect('doctor_list')

    return render(request, 'add_doctor.html')


# EDIT
@login_required
def edit_doctor(request, id):
    doctor = get_object_or_404(Doctor, id=id)

    if request.method == "POST":
        doctor.name = request.POST['name']
        doctor.specialization = request.POST['specialization']
        doctor.phone = request.POST['phone']
        doctor.email = request.POST['email']
        doctor.experience = request.POST['experience']

        if request.FILES.get('image'):
            doctor.image = request.FILES.get('image')

        doctor.save()
        return redirect('doctor_list')

    return render(request, 'edit_doctor.html', {'doctor': doctor})


# DELETE
@login_required
def delete_doctor(request, id):
    doctor = get_object_or_404(Doctor, id=id)
    doctor.delete()
    return redirect('doctor_list')