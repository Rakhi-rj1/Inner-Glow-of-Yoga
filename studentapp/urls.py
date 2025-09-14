from django.contrib import admin
from django.urls import path

#for call views
from . import views



urlpatterns = [    
    path('',views.studenthome),
    path('courselist3/',views.courselist3),
    path('batchlist2/',views.batchlist2),   
    path('admission/',views.admission1),
    path('success/',views.success),
    path('logout2/',views.logout2),
    path('yourbatch/',views.yourbatch),
   
]
