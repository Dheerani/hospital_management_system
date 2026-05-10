from django.urls import path
from . import views
from .views import doctor_list, add_doctor, delete_doctor

urlpatterns = [
    path('', doctor_list, name='doctor_list'),
    path('add/', add_doctor, name='add_doctor'),
    path('delete/<int:id>/', delete_doctor, name='delete_doctor'),
    path('edit/<int:id>/', views.edit_doctor, name='edit_doctor'),
]