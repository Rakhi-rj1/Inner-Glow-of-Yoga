import email
from os import name
import select
from django.shortcuts import render,redirect
from . import models

from django.contrib.auth import logout

#for file uploading
from django.core.files.storage import FileSystemStorage

#for date
import datetime


def adminhome(request):
    #for fetch session data dt 10 oct ---------------------
    email=request.session.get("email")
    role=request.session.get("role")
    name=request.session.get("name")
    
    return render(request,"adminhome.html",{"email":email,"role":role,"name":name})

def logout1(request):
   return redirect("http://localhost:8000/")

def courseentry2(request):
    if request.method=="GET":
     return render(request,"courseentry2.html",{'msg':''})
    else:
     coursename=request.POST.get("coursename")
     duration=request.POST.get("duration")
     fees=request.POST.get("fees")
     coursedetail=request.POST.get("coursedetail")
     obj=models.coursenew(coursename=coursename,duration=duration,fees=fees,coursedetail=coursedetail)          
     obj.save()
     return render(request,"courseentry2.html",{'msg':'Record Saved'})  
    

def courselist1(request):
    #select * from course
    obj=models.coursenew.objects.all()
    return render(request,"courselist1.html",{'obj':obj})


def addbatch(request):
    if request.method=="GET":
     #select * from coursenew
     obj=models.coursenew.objects.all()   
     return render(request,"addbatch.html",{'obj':obj,'msg':''})
    else:
     batchtitle=request.POST.get("batchtitle")     
     startdate=request.POST.get("startdate")
     batchtime=request.POST.get("batchtime")
     facultyname=request.POST.get("facultyname")
     batchstatus=1 #upcoming batch
     courseid=request.POST.get("courseid")
     #print("date - ",startdate)
     temp=models.batch(batchtitle=batchtitle,startdate=startdate,batchtime=batchtime,facultyname=facultyname,batchstatus=batchstatus,courseid_id=courseid)
     temp.save()
     return render(request,"addbatch.html",{'obj':'','msg':'Record Saved'})  
       
def batchlist1(request):
    #select * from course
    obj=models.batch.objects.filter(batchstatus=1)
    return render(request,"batchlist1.html",{'obj':obj})
