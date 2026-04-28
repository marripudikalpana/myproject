from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def display(request):
    obj=HttpResponse('we are learning djnago!!!')
    return obj