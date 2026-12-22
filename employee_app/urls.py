from .views import print_hello, dashboard,login_view,employee_register,dashboard_employee,my_profile
from django.urls import path
from . import views

urlpatterns = [
    path('home/',print_hello,),
    path('', login_view), 
    path('dashboard/', dashboard,name='dashboard'),
    path('employee_register/', employee_register, name='employee_register'),
    path('dashboard_employee/', dashboard_employee, name='dashboard_employee'),
    path('my-profile/', views.my_profile, name='my_profile'),
    

]