"""
URL configuration for government_employee project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path,include
from employee_app.views import login_view,register,forgot_password,logout_view,employee_register


urlpatterns = [
    path('admin/', admin.site.urls),
    path('employee_app/',include('employee_app.urls')),
    path('', login_view,name="login"),
    path('register/',register),
    path('forgot_password/', forgot_password),
    path('logout/', logout_view, name='login'),
    path('employee_register/', employee_register, name='employee_register'),
       
]
