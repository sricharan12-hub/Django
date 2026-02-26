from .models import Task
from rest_framework.serializers import ModelSerializer,Serializer
from django.contrib.auth.models import User
from rest_framework import serializers

class TaskSerializer(Serializer):
    username = serializers.CharField(max_length=4)
    password = serializers.CharField()
    def validate_password(self, value):
        if len(value) > 4:
            raise serializers.ValidationError(detail="password is invalid")
        return value
    def validate(self, object):
        
        print(object)
        return object
        



class Userserializer(ModelSerializer):
    class Meta:
        model=User
        # fields = "__all__" for all fields
        fields = ["username","password"]

class TasksSerializer(ModelSerializer):
    # user = Userserializer(read_only=True)
    class Meta:
        model = Task
        fields = "__all__"
        read_only_fields = ['user']
    def validate_name(self, value):
        if len(value) > 10:
            raise serializers.ValidationError(detail="length of name should be less than 10")
        if len(value) < 3:
            raise serializers.ValidationError(detail="length of name should be more than 3")
        return value
    


    




