from django.db import models
# Create your models here.

class Contact(models.Model):
    name=models.CharField(max_length=30)
    email=models.EmailField()
    message=models.TextField()

class Form(models.Model):
    name=models.CharField(max_length=30)
    email=models.EmailField()
    mobileno=models.CharField(max_length=30)
    dateofbirth=models.DateField()
    address=models.TextField()
    gender=models.TextField()
    password=models.TextField()
    role=models.CharField(max_length=10)


