from django.urls import path
from . import views

urlpatterns = [

    path('', views.billing_list, name='billing_list'),
    path('add/', views.add_billing, name='add_billing'),

    path('billing/download/<int:id>/', views.download_billing, name='download_billing'),
    path('edit/<int:id>/', views.edit_billing, name='edit_billing'),
    path('billing/view/<int:id>/', views.view_billing, name='view_billing'),

    path('delete/<int:id>/', views.delete_billing, name='delete_billing'),

]