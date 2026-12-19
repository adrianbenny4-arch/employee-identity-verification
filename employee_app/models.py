from django.db import models

# Create your models here.
class employee(models.model):
    employee_name = models.CharField(max_length=100)
    email = models.emailfield(unique=True)
    phone = models.CharField(max_length=15)
    employee_id = models.CharField(max_length=50, unique=True)
    department

