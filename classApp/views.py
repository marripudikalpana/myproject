from django.shortcuts import render,redirect
from django.views import View
from django.urls import reverse_lazy
from django.views.generic.edit import CreateView,UpdateView
from django.views.generic import ListView
from DBApp.models import Employee
from .form import FirstForm,EmpForm
# Create your views here.
class FirstCBV(View):
    def get(self,request):
        emptyform=FirstForm()
        return render(request,'classApp/first.html',{'form':emptyform})
    def post(self,request):
       
        dataform=FirstForm(request.POST)
        emptyform=FirstForm()
        if dataform.is_valid()==True:
            v1=dataform.cleaned_data['value1']
            v2=dataform.cleaned_data['value2']
            res=v1+v2
            return render(request,'classApp/first.html',{'result':res,'form':emptyform})
        else:
           return render(request,'classApp/first.html',{'form':dataform})
       

class InsertView(CreateView):
    model=Employee
    fields='__all__'
    template_name='classApp/insert.html'
    success_url = reverse_lazy('homeurl')
class SelectView(ListView):
    model=Employee
    template_name='classApp/select.html'
class ModifyView(UpdateView):
    model=Employee
    fields='__all__'
    template_name='classApp/update.html'
    success_url=reverse_lazy('homeurl')
class InsertForm(View):
    def get(self,request):
        emptyform=EmpForm()
        return render(request,'classApp/insertform.html',{'form':emptyform})
    def post(self,request):
        dataform=EmpForm(request.POST,request.FILES)
        if dataform.is_valid()==True:
            dataform.save()
            return redirect('homeurl')
        else:
            return render(request,'classApp/insertform.html',{'form':dataform})
class SessionView(View):
    def get(self,request):
        return render(request,'classApp/session.html')
    def post(self,request):
        request.session.modified=True
        item=request.POST.get('t1')
        if 'data' in request.session:
            request.session['data'].append(item)
        else:
            request.session['data']=[item]
        print(request.session['data'])
        return render(request,'classApp/session.html',{'item':' '.join(request.session['data'])})