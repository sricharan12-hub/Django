from django.shortcuts import render
from app.serializers import UserSerializer
from django.contrib.auth.models import User
from rest_framework.mixins import CreateModelMixin,ListModelMixin,UpdateModelMixin,DestroyModelMixin,RetrieveModelMixin
from rest_framework.generics import GenericAPIView
from rest_framework.generics import ListAPIView,UpdateAPIView,RetrieveAPIView,ListCreateAPIView,CreateAPIView,RetrieveUpdateDestroyAPIView
from rest_framework.viewsets import ModelViewSet


class UserList(CreateModelMixin,ListModelMixin,GenericAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    def post(self,request):
        return self.create(request)
    def get(self,request):
        return self.list(request)

class ChangeUser(UpdateModelMixin,DestroyModelMixin,RetrieveModelMixin,GenericAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer

    def put(self,request,*args,**kwargs):
        return self.partial_update(request,*args,**kwargs)
    
    def delete(self,request,*args,**kwargs):
        return self.destroy(request,*args,**kwargs)
    
    def get(self,request,*args,**kwargs):
        return self.retrieve(request,*args,**kwargs)
    

class GenericUser(RetrieveUpdateDestroyAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer


class GenericAddUser(ListCreateAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer



class ModelUser(ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer






    

