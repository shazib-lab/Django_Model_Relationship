from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path,include
from my_app.views import *

urlpatterns = [
    path('department_list/', department_list, name="department_list"),
    path('department_add/', department_add, name="department_add"),
    
    #------employee----
    path('employee_cards/', employee_cards, name="employee_cards"),
    path('employee_form/', employee_form, name="employee_form"),
    
    #--------BasicInfo--------
    path('basicInfocard/', basicInfocard, name="basicInfocard",),
    path('basicinfoform/', basicinfoform, name="basicinfoform"),
    
    
    
    
]
