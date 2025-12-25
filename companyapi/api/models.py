from django.db import models

# Create your models here.

class Company(models.Model):
    company_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    location = models.CharField(max_length=100)
    about = models.TextField()
    type = models.CharField(max_length=100, choices=(
        ('Marketing', 'Marketing'),
        ('IT Services', 'IT Services'),
        ('Manifacturing', 'Manifacturing')))
    added_date = models.DateTimeField(auto_now=True)
    active = models.BooleanField(default=True)

    def __str__(self):
        return self.name

class Employee(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    address = models.CharField(max_length=100)
    phone = models.CharField(max_length=10)
    about = models.TextField(max_length=100)
    position = models.CharField(max_length=100, choices=(
        ('SDE', 'SDE'),
        ('Manager', 'Manager'),
        ('Sales','Sales'),
        ('CEO', 'CEO')
    ))
    company = models.ForeignKey(Company, on_delete=models.CASCADE)