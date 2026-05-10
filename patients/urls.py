from django.urls import path
from . import views
from .views import patient_list, add_patient, edit_patient, delete_patient

urlpatterns = [
    path('', patient_list, name='patient_list'),
    path('add/', add_patient, name='add_patient'),
    path('edit/<int:id>/', edit_patient, name='edit_patient'),
    path('delete/<int:id>/', delete_patient, name='delete_patient'),
    path('patient/toggle/<int:id>/', views.toggle_admission, name='toggle_admission'),
    path('patient/<int:id>/', views.patient_profile, name='patient_profile'),
]