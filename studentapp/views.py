
import email
from os import name
import select
from django.shortcuts import render,redirect
from adminapp.models import coursenew,batch
from . import models

from django.contrib.auth import logout

#for file uploading
from django.core.files.storage import FileSystemStorage

#for date
import datetime


def studenthome(request):
    email=request.session.get("email")
    role=request.session.get("role")
    name=request.session.get("name")
    return render(request,"studenthome.html",{'email':email,'role':role,'name':name})

def logout2(request):
   return redirect("http://localhost:8000/")

def courselist3(request):
    #select * from coursenew
    obj=coursenew.objects.all()
    return render(request,"courselist3.html",{'obj':obj})

def batchlist2(request):
    #select * from batch
    obj=batch.objects.filter(batchstatus=1)
    return render(request,"batchlist2.html",{'obj':obj})

def admission1(request):
    if request.method=="GET":
     #for fetch query string data
     batchid=request.GET.get("batchid")    
     #s=select * from batch where batchid=batchid
     #obj=batch.objects.raw(s)
     obj=batch.objects.filter(batchid=batchid)
     return render(request,"admission.html",{'obj':obj,'msg':''})
    else:
     x=datetime.datetime.now()
     admissiondate=x.strftime("%Y-%m-%d")
     print("date - ",admissiondate)     
     batchid=request.POST.get("batchid")
     email=request.session.get("email") 
     name=request.session.get("name")
     res=models.admission1(admissiondate=admissiondate,batchid=batchid,email=email,name=name)      
     res.save()
     return redirect("/studenthome/success/")  

def success(request):
   return render(request,"success.html")    
       
def yourbatch(request):
    email=request.session.get("email") 
    obj=models.admission1.objects.filter(email=email)
    
    return render(request,"yourbatch.html",{'obj':obj})