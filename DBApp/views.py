from django.shortcuts import render,redirect
from .models import Employee,Department
from django.http import HttpResponse

# Create your views here.
def insertemployee(request):
    if request.method == 'GET':
        depts=Department.objects.all()
        return render(request,'DBApp/insert.html',{'departments':depts})
    if request.method =='POST':
        eno=int(request.POST['eno'])
        ename=request.POST['ename']
        esal=int(request.POST['esal'])
        epic=request.FILES['epic']
        evideo=request.FILES['evideo']
        edeptno=int(request.POST['edept'])
        dobj=Department.objects.get(deptno=edeptno)
        eobj = Employee.objects.create(empnumber=eno,empname=ename,salary=esal,profile_pic=epic,selfie_video=evideo,dept=dobj)
        return redirect('homeurl')
def selectemployee(request):
    emps = Employee.objects.all()
    return render(request,'DBApp/select.html',{'employees':emps})
def updateemployee(request,eno):
    if request.method == 'GET':
        emp = Employee.objects.get(empnumber=eno)
        return render(request,'DBApp/update.html',{'employee': emp})
    if request.method == 'POST':
        ename = request.POST['ename']
        esal = int(request.POST['esal'])
        emp = Employee.objects.get(empnumber=eno)
        emp.empname = ename
        emp.salary = esal
        emp.save()
        return redirect('homeurl')
def deleteemployee(request,eno):
    if request.method == 'GET':
        emp = Employee.objects.get(empnumber=eno)
        return render(request,'DBApp/delete.html',{'employee':emp})
    if request.method == 'POST':
        emp = Employee.objects.get(empnumber=eno)
        emp.delete()
        return redirect('homeurl')

    
