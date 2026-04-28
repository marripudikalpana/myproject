from django.urls import path
from .views import InsertView

from . import views
urlpatterns=[
    path('first/',views.FirstCBV.as_view()),
    path('insert/',views.InsertView.as_view()),
    path('select/',views.SelectView.as_view()),
    path('update/<int:pk>/',views.ModifyView.as_view()),
    path('insertform/',views.InsertForm.as_view()),
    path('session/',views.SessionView.as_view())
]