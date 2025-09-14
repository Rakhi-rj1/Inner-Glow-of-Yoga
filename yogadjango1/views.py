import email
from django.shortcuts import render, redirect
from django.http import HttpResponse
from yogadjango1.models import *
from . import models

#for display images
from django.conf import settings
media_url=settings.MEDIA_URL

def index(request):
    return render(request,'index.html')

def about(request):
    return render(request,'about.html')


def form(request):
 if request.method=="GET":
     return render(request,"form.html")
 else:
    name=request.POST.get('name')
    email=request.POST.get('email')
    mobileno=request.POST.get('mobileno')
    dateofbirth=request.POST.get('dateofbirth')
    address=request.POST.get('address')
    gender=request.POST.get('gender')
    password=request.POST.get('password')
    role="student"
    us=models.Form(name=name,email=email,mobileno=mobileno,dateofbirth=dateofbirth,address=address,gender=gender,password=password,role=role)
    us.save()
    return render(request,'form.html',{})

def contact(request):
    return render(request,'contact.html')
def enquiry(request):
    vname=request.POST['tname']
    vemail=request.POST['temail']
    vmessage=request.POST['tmessage']
    us=Contact(name=vname,email=vemail,message=vmessage)
    us.save()
    return render(request,'contact.html',{})

    

def courses(request):
    return render(request,'courses.html')


def gallery(request):
    return render(request,'gallery.html')


def login1(request):
    if request.method=="GET":
     return render(request,"login.html")
    else:
     email=request.POST.get('email')
   
     password=request.POST.get('password')
     result=models.Form.objects.filter(email=email,password=password)
     if len(result)>0:
       #print("login success")
       role=result[0].role
       name=result[0].name
       #print("role=",role)
       #For create new session dt 10 oct ---------------------------
       request.session["email"]=email
       request.session["name"]=name
       request.session["role"]=role
       #-----------------------------------------------------
       if role=="admin":
        return redirect("/adminhome/")
       elif role=="student":
        return redirect("/studenthome/")
      
     else:
       print("invalid emailid or pwd")      
    return render(request,"login.html")
