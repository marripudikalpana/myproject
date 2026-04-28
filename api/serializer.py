from rest_framework import serializers
from DBApp.models import Employee
from rest_framework.exceptions import ValidationError 
class EmpSerializer(serializers.ModelSerializer):
    class Meta:
         model=Employee
         fields=['empnumber','empname','salary']
class CustomSerializer(serializers.Serializer):
     empnumber=serializers.IntegerField()
     firstname=serializers.CharField(max_length=20)
     lastname=serializers.CharField(max_length=20)
     salary=serializers.IntegerField()
     bonus=serializers.IntegerField()
     def create(self,validated_data):
          eno=validated_data['empnumber']
          fname=validated_data['firstname']
          lname=validated_data['lastname']
          esal=validated_data['salary']
          ebonus=validated_data['bonus']
          eobj=Employee.objects.create(empnumber=eno,empname=fname+' '+lname,salary=esal+ebonus)
          return eobj
     def validate(self,validated_data):
          if validated_data['salary']<0:
               raise ValidationError('Negative salaries are not accepted')
          return validated_data
     def update(self,instance,validated_data):
          instance.empname=validated_data['firstname']+' '+validated_data['lastname']
          instance.salary=validated_data['salary']+validated_data['bonus']
          instance.save()
          return instance
     
