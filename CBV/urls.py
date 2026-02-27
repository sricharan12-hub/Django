from django.urls import path,include
from .views import *
from rest_framework.routers import DefaultRouter
router = DefaultRouter()
router.register(r"users",ModelUser)
urlpatterns = [
    path("user",UserList.as_view()),
    path("change-user/<pk>",ChangeUser.as_view()),
    path('get-user/<pk>',GenericUser.as_view()),
    path("add-user",GenericAddUser.as_view()),
    path("",include(router.urls))
    
]