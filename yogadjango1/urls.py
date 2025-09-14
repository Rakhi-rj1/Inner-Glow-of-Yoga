
from django.contrib import admin
from django.urls import path, include
from . import views

urlpatterns = [
    
    path('admin/', admin.site.urls),
    path('',views.index),
    path('about/',views.about),
    path('form/',views.form),
    path('gallery/',views.gallery),
    path('contact/',views.contact),
    path('enquiry/',views.enquiry), 
    path('courses/',views.courses),
    path('login1/',views.login1),
    path('adminhome/',include('adminapp.urls')),
    path('studenthome/',include('studentapp.urls')),
    


]
