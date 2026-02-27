from rest_framework import serializers
from rest_framework.serializers import ModelSerializer,Serializer
from django.contrib.auth.models import User
from django.contrib.auth.hashers import make_password,check_password
from rest_framework.views import APIView

class UserSerializer(ModelSerializer):
    class Meta:
        model = User
        fields = ["username","password"]
    def update(self, instance, data):
        Password = (data["password"])
        hashing = make_password(Password,salt=10)
        instance.password = hashing
        instance.save()
        return instance
    def create(self,data):  
        hashing = make_password(data["password"])
        # print(hashing)
        data["password"] = hashing
        return (User.objects.create(**data))

    


    

        
