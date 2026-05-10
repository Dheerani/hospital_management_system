from django.urls import path
from .views import home, login_view, logout_view, register_view
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', home, name='home'),
    path('login/', login_view, name='login'),
    path('logout/', logout_view, name='logout'),
    path('register/', register_view, name='register'),
    path('profile/', views.user_profile, name='user_profile'), 
    path('profile/edit/', views.edit_profile, name='edit_profile'),
       path('profile/change-password/', auth_views.PasswordChangeView.as_view(
        template_name='change_password.html',
        success_url='/profile/'
    ), name='change_password'),
    
]