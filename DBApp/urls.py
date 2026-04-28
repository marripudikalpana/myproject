from django.urls import path
from .import views

urlpatterns= [
    path('insert/',views.insertemployee, name='inserturl'),
    path('home/',views.selectemployee, name='homeurl'),
    path('update/<int:eno>/',views.updateemployee, name='updateurl'),
    path('delete/<int:eno>/',views.deleteemployee, name='deleteurl')

]