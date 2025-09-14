from django.contrib import admin
from django.urls import path

#for call views
from . import views

#for file uploading .......................
from django.conf.urls.static import static
from django.conf import settings
#.....................................


urlpatterns = [    
    path('',views.adminhome),
    path('logout1/',views.logout1),
    path('courseentry2/',views.courseentry2),  
    path('courselist1/',views.courselist1),
    path('addbatch/',views.addbatch),    
    path('batchlist1/',views.batchlist1), 
    
]+static(settings.MEDIA_URL,
document_root=settings.MEDIA_ROOT)

