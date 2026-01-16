from django.db import models

# Create your models here.
class DepartmentModel(models.Model):
    name=models.CharField(max_length=150, null=True)
    
    def __str__(self):
        return self.name
    
    
class EmployeeModel(models.Model):
    emp_name=models.CharField( max_length=100, null=True)
    emp_id=models.IntegerField(null=True)
    department=models.ForeignKey(DepartmentModel, on_delete=models.CASCADE, related_name="department_name", max_length=100, null=True)
    DESIGNATION=[
        ('Staff', 'Staff'),
        ('CEO', 'CEO'),
        ('Manager', 'Manager'),
        ('Supervisor', 'Supervisor')
    ]
    designation=models.CharField(choices=DESIGNATION, max_length=100, null=True)
    salary=models.IntegerField(null=True)
    
    def __str__(self):
        return self.emp_name
    
    
class BasicInfoModel(models.Model):
    employee=models.OneToOneField(EmployeeModel, on_delete=models.CASCADE, max_length=100, null=True)
    image = models.ImageField(upload_to='image/picture', null=True, blank=True)

    GENDER=[
        ('Male', 'Male'),
        ('Female', 'Female'),
    ]
    gender=models.CharField(choices=GENDER, max_length=100, null=True)
    email=models.EmailField(unique=True, null=True, max_length=100)
    contact=models.CharField(max_length=15, null=True)
    address=models.TextField(null=True)
    
    