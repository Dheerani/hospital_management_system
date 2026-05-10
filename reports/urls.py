from django.urls import path
from . import views

urlpatterns = [

    # LIST
    path('', views.report_list, name='report_list'),

    # ADD
    path('add/', views.add_report, name='add_report'),

    # VIEW
    path('view/<int:id>/', views.view_report, name='view_report'),

    # EDIT
    path('edit/<int:id>/', views.edit_report, name='edit_report'),

    # DELETE
    path('delete/<int:id>/', views.delete_report, name='delete_report'),
]