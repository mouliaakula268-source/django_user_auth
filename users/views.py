from django.shortcuts import render, redirect
from .models import User

def signup_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')

        User.objects.create(
            username=username,
            email=email,
            password=password
        )

        return redirect('login')

    return render(request, 'users/signup.html')

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = User.objects.filter(username=username, password=password).first()

        if user:
            return redirect('dashboard')

    return render(request, 'users/login.html')

def dashboard(request):
    return render(request, 'users/dashboard.html')

