from django.contrib import admin
from django.urls import path
from .views import *
from rest_framework_simplejwt.views import TokenObtainPairView

urlpatterns = [
    path('add-user',RegisterUser),
    path('addadmin-user',RegisterAdmin),
    path('get-user',getUsers),
    path('delete-user',deleteUser),
    path('update-user',updateUser),


    path('login',TokenObtainPairView.as_view()),
 
    
    path('check',Checking),
    path('add_task/',addTaskOne),
    path('get-task',getTask),
    path('delete-task',deleteTask),
    path('update-task',updateTask),

]
