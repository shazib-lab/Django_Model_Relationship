from django.shortcuts import render,redirect
from .models import *
from .forms import *
# Create your views here.
def department_list(request):
    department_data=DepartmentModel.objects.all()
    context={
        'departmet_data':department_data
    }
    return render(request, 'department/list.html', context)



def department_add(request):
    if request.method=="POST":
        form_d=DepartmentForm(request.POST)
        if form_d.is_valid():
            form_d.save()
            return redirect('department_list')
            
    form_d=DepartmentForm()
    context={
        'form_d':form_d
    }
    return render(request, 'department/addform.html', context)
#----------employee--------
def employee_cards(request):
    employee_data=EmployeeModel.objects.all()
    context={
        'employee_data':employee_data
    }
    
    return render(request, 'Employee/cards.html', context)

def employee_form(request):
    if request.method=="POST":
        form_em=EmployeeForm(request.POST)
        if form_em.is_valid():
            form_em.save()
            return redirect('employee_cards')
    form_em=EmployeeForm()
    context={
        'form_em':form_em
    }
    
    return render(request, 'Employee/form.html',context)

#--------BasicInfo-------
def basicInfocard(request):
    basic_data=BasicInfoModel.objects.all()
    context={
        'basic_data':basic_data
    }
    
    return render(request, 'basicinfo/cardbasic.html', context)

def basicinfoform(request):
    if request.method=="POST":
        basic_form=BasicInfoForm(request.POST, request.FILES)
        if basic_form.is_valid():
            basic_form.save()
            return redirect('basicInfocard')
    basic_form=BasicInfoForm()
    context={
        'basic_form':basic_form
    }
    
    return render(request, 'basicinfo/formbasic.html',context)
