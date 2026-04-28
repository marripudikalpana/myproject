from django.urls import path
from . import views
from rest_framework.routers import DefaultRouter
routers=DefaultRouter()
routers.register('EmployeeViewSet',views.EmpViewSet,basename='employee')
urlpatterns=[
    path('Employee',views.EmployeeAPI.as_view()),
    path('Employee<int:pk>/',views.ModifyEMPAPI.as_view()),
    path('CustomEmployee',views.CustomEmployeeAPI.as_view()),
    path('CustomEmployee<int:pk>/',views.CustomModifyEmpAPI.as_view())
    
]
urlpatterns = urlpatterns+routers.urls

