from .views import print_hello, dashboard,login_view,employee_register
from django.urls import path
from . import views

urlpatterns = [
    path('home/',print_hello,),
    path('', login_view), 
    path('dashboard/', dashboard,name='dashboard'),
    path('employee_register/', employee_register, name='employee_register'),
]