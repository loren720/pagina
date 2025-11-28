from django.urls import path
from . import views 

urlpatterns = [
  
    path('saludo1/', views.saludo1, name="saludo1"),
    path('saludo2/', views.saludo2, name="saludo2"), 
    
]