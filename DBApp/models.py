from django.db import models

# Create your models here.
class Department(models.Model):
    deptno=models.IntegerField(primary_key=True)
    deptname=models.CharField(max_length=20)
    location=models.CharField(max_length=20)
    def __str__(self):
        return self.deptname

class Employee(models.Model):
    empnumber= models.IntegerField(primary_key=True)
    empname = models.CharField(max_length=20)
    salary = models.IntegerField(null=True)
    profile_pic= models.ImageField(upload_to='images/',null=True)
    selfie_video= models.FileField(upload_to='videos/',null=True)
    dept=models.ForeignKey(Department,on_delete=models.SET_NULL,null=True)
    def __str__(self):
        return self.empname
   
    