from django import forms
from .models import *

class DepartmentForm(forms.ModelForm):
    class Meta:
        model=DepartmentModel
        fields='__all__'
        
        
class EmployeeForm(forms.ModelForm):
    class Meta:
        model=EmployeeModel
        fields='__all__'
        
        
class BasicInfoForm(forms.ModelForm):
    class Meta:
        model=BasicInfoModel
        fields='__all__'