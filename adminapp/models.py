from django.db import models

# Create your models here.
class coursenew(models.Model):
    courseid=models.AutoField(primary_key=True)
    coursename=models.CharField(max_length=25)
    duration=models.IntegerField()
    fees=models.IntegerField()
    coursedetail=models.CharField(max_length=200)


class batch(models.Model):
    courseid=models.ForeignKey("coursenew",on_delete=models.CASCADE)  
    batchid=models.AutoField(primary_key=True)
    batchtitle=models.CharField(max_length=25)
    startdate=models.DateField()
    batchtime=models.CharField(max_length=30)
    facultyname=models.CharField(max_length=40)
    batchstatus=models.IntegerField()