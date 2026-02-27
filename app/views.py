from django.shortcuts import render
from rest_framework.generics import ListAPIView
from django.contrib.auth.models import User
from .serializers import UserSerializer
from rest_framework.pagination import PageNumberPagination,CursorPagination
from rest_framework.mixins import CreateModelMixin,ListModelMixin,UpdateModelMixin,DestroyModelMixin,RetrieveModelMixin
from rest_framework.generics import GenericAPIView

class PageView(CursorPagination):
    serializer_class = UserSerializer
    ordering = "id"

class UserView(ListAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    pagination_class = PageView
    
    # class UserPagination(PageNumberPagination):
    #     page_size = 10
    #     page_query_name="no_of_pages" 
    #     # max_page_size = 50
    # pagination_class = UserPagination






 