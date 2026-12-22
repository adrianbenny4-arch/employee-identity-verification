from django.db import models

# Create your models here.

class employee(models.Model):

    employee_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    employee_id = models.CharField(max_length=50, unique=True)
    department = models.CharField(max_length=100)
    designation = models.CharField(max_length=100)
    office_address = models.TextField()

    def __str__(self):
        return self.employee_name
