from django.shortcuts import render,redirect
from django.http import HttpResponse
from django.contrib.auth.models import User
from django.contrib.auth import logout
from django.contrib import messages 
from .models import employee
from django.contrib.auth import authenticate, login as auth_login

# Create your views here.
def print_hello(request):
    return HttpResponse("hello django")
def login_view(request):
    if request.method == "POST":

        username = request.POST.get('username')
        password = request.POST.get('password')

        print("username :",username)
        user = authenticate(
            request,
            username=username,
            password=password
        )

        print(user)

        if user is not None:
            auth_login(request, user)
            print("login")
            return redirect('dashboard')

        else:
            print("failed")
            return render(request, 'login.html', {
                'error': 'invalid username or password'
            })
        
    return render(request, 'login.html')
def register(request):
    if request.method == "POST":

        email = request.POST.get('email') 
        username = request.POST.get('username')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if password != confirm_password:
            return render(request, 'register.html', {
                'error': 'password do not match'
            })

    
        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        return redirect('login')
    
    return render(request, 'register.html')
def forgot_password(request):
    return render(request, 'forgot_password.html')
def dashboard(request):
    return render(request, 'dashboard.html')
def logout_view(request):
    if request.method == 'POST':
        logout(request)
    return redirect('login')
def employee_register(request):
    if request.method == 'post':
        employee_name = request.POST.get('employee_name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        employee_id = request.POST.get('employee_id')
        department = request.POST.get('department')
        designation = request.POST.get('designation')
        office_address = request.POST.get('office_address')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        employee.object.create(
            employee_name=employee_name,
            email=email,
            phone=phone,
            employee_id=employee_id,
            department=department,
            designation=designation,
            office_address=office_address
        )
        messages.success(request, "Registration successful!")
        return redirect('login')
    return render(request, 'employee_register.html')
        