from django.urls import path 
from . import views

urlpatterns = [
    path('courses/', views.courses, name = 'courses'), 
    path('greet/', views.greet, name = 'greet'), 
]