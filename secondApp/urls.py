from django.urls import path,include
from .import views
urlpatterns= [
    path('hello/',views.info),
    path('wish/',views.wishes),
    path('calculator/',views.calculator),
    path('mtable/',views.mathtable),
]