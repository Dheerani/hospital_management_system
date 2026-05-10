from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from .forms import RegisterForm
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from .models import UserProfile
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import PasswordChangeView

@login_required
class CustomPasswordChangeView(PasswordChangeView):
    template_name = 'change_password.html'
    success_url = '/profile/'

    def form_valid(self, form):
        messages.success(self.request, "Password changed successfully!")
        return super().form_valid(form)


# HOME
def home(request):
    return render(request, 'home.html')

def user_profile(request):
    return render(request, 'user_profile.html')

@login_required
def edit_profile(request):
    user = request.user
    profile, created = UserProfile.objects.get_or_create(user=user)

    if request.method == "POST":
        user.username = request.POST.get('username')
        user.email = request.POST.get('email')
        user.first_name = request.POST.get('first_name')
        user.last_name = request.POST.get('last_name')
        user.save()

        if 'image' in request.FILES:
            profile.image = request.FILES['image']
            profile.save()

        return redirect('user_profile')

    return render(request, 'edit_profile.html', {
        'user': user,
        'profile': profile
    })


# REGISTER
def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()
            messages.success(request, "Account created successfully!")
            return redirect('login')
    else:
        form = RegisterForm()

    return render(request, 'register.html', {'form': form})


# LOGIN
def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('home')
    else:
        form = AuthenticationForm()

    return render(request, 'login.html', {'form': form})


# LOGOUT
@login_required
def logout_view(request):
    logout(request)
    return redirect('login')
