from django.db import models

# Create your models here.
class admission1(models.Model):
    admissionno=models.AutoField(primary_key=True)
    admissiondate=models.DateField()
    batchid=models.IntegerField()
    email=models.CharField(max_length=40)
    name=models.CharField(max_length=30)