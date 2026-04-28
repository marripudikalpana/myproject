from django.shortcuts import render
from rest_framework.decorators import api_view
from DBApp.models import Employee
from.serializer import EmpSerializer,CustomSerializer
from rest_framework.response import Response
from rest_framework.status import HTTP_200_OK,HTTP_201_CREATED,HTTP_400_BAD_REQUEST
from rest_framework.views import APIView
from rest_framework.pagination import PageNumberPagination
from rest_framework.viewsets import ViewSet
# Create your views here.
@api_view(['GET','POST'])
def getemployees(request):
    if request.method=='GET':
        emps=Employee.objects.all()
        s_obj=EmpSerializer(emps,many=True)
        return Response(s_obj.data)
    if request.method=='POST':
        s_obj=EmpSerializer(data=request.data)
        if s_obj.is_valid()==True:
            s_obj.save()
            return Response(s_obj.data,status=HTTP_201_CREATED)
        else:
            return Response(s_obj.errors,status=HTTP_400_BAD_REQUEST)
class EmployeeAPI(APIView):
    def get(self,request):
        emps=Employee.objects.all()
        paginator=PageNumberPagination()
        paginator.page_size=3
        p_obj=paginator.paginate_queryset(emps,request)
        s_obj=EmpSerializer(p_obj,many=True)
        return paginator.get_paginated_response(s_obj.data)
    def post(self,request):
       s_obj=EmpSerializer(data=request.data)
       if s_obj.is_valid()==True:
           s_obj.save()
           return Response(status=HTTP_201_CREATED)
       else:
           return Response(s_obj.errors,status=HTTP_400_BAD_REQUEST)
class ModifyEMPAPI(APIView):
    def get(self,request,pk):
            try:   
                emp=Employee.objects.get(empnumber=pk)
            except Employee.DoesNotExist:
                return Response({'error':'Employee does not exists'},status=HTTP_400_BAD_REQUEST)
            s_obj=EmpSerializer(emp)
            return Response(s_obj.data,status=HTTP_200_OK)
    def put(self,request,pk):
        emp=Employee.objects.get(empnumber=pk)
        s_obj=EmpSerializer(emp,data=request.data)
        if s_obj.is_valid()==True:

            s_obj.save()
            return Response(status=HTTP_200_OK)
        else:
            return Response(s_obj.errors,status=HTTP_400_BAD_REQUEST)

    def delete(self,request,pk):
        emp=Employee.objects.get(empnumber=pk)
        emp.delete()
        return Response(status=HTTP_200_OK)
class CustomEmployeeAPI(APIView):
    def get(self,request):
        emps=Employee.objects.all()
        s_obj=EmpSerializer(emps,many=True)
        return Response(s_obj.data,status=HTTP_200_OK)
    def post(self,request):
        s_obj = CustomSerializer(data=request.data)
        if s_obj.is_valid()==True:
            s_obj.save()
            return Response(status=HTTP_201_CREATED)
        else:
            return Response(s_obj.errors,status=HTTP_400_BAD_REQUEST)
class CustomModifyEmpAPI(APIView):
    def get(self,request,pk):
        emp=Employee.objects.get(empnumber=pk)
        s_obj=EmpSerializer(emp)
        return Response(s_obj.data,status=HTTP_200_OK)
    def put(self,request,pk):
        emp=Employee.objects.get(empnumber=pk)
        s_obj=CustomSerializer(emp,data=request.data)
        if s_obj.is_valid()==True:
            s_obj.save()
            return Response(status=HTTP_200_OK)
        else:
            return Response(s_obj.errors,status=HTTP_400_BAD_REQUEST)

class EmpViewSet(ViewSet):
    def list(self,request):
        emps = Employee.objects.all()
        s_obj=EmpSerializer(emps,many=True)
        return Response(s_obj.data)

    def update(self,request,pk):
        pass
    def retrieve(self,request,pk):
        emp = Employee.objects.get(empnumber=pk)
        s_obj = EmpSerializer(emp)
        return Response(s_obj.data)
    def destroy(self,request,pk):
        pass


        