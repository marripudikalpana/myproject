from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def info(request):
    return HttpResponse('we will get job in this year(2026)')

def wishes(request):
    obj=render(request,'second.html')
    return obj
def calculator(request):
    if request.method =='GET':
        return render(request,'secondApp/calculator.html')
    if request.method =='POST':
        v1=int(request.POST.get('t1'))
        v2=int(request.POST.get('t2'))
        res = v1+v2
        if 'add' in request.POST:
            res=v1+v2
            action='Addition'
        elif 'sub' in request.POST:
            res = v1-v2
            action='Subtraction'
        elif 'multi' in request.POST:
            res = v1*v2
            action='Multiplication'
        else:
            res = v2/v1
            action='Division'
        return render(request,'secondApp/calculator.html',{'result':res,'action':action})
    
def mathtable(request):
    if request.method == 'GET':
        return render(request,'secondApp/mtable.html')
    if request.method == 'POST':
        num=int(request.POST['t1'])
        output=[]
        for i in range(1,11):
            output.append(str(num)+' * '+str(i)+' = '+str(i*num))
        return render(request,'secondApp/mtable.html',{'output':output})