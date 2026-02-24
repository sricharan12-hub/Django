from django.shortcuts import render
from .models import Task
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse
from django.contrib.auth import authenticate
from rest_framework.decorators import api_view,permission_classes
from rest_framework.permissions import IsAuthenticated,IsAdminUser,AllowAny
from django.contrib.auth.models import User




@api_view(["GET"])
def Checking(request):
    isauthenticated = (request.user.is_authenticated)
    print(isauthenticated);
    return JsonResponse({"msg":"checking"})


@api_view(["POST"])
@permission_classes([IsAuthenticated])
def addTask(request):
    Task.objects.create(Name=request.data["Name"],Description=request.data["Description"])
    return JsonResponse({"msg":"Task Added"})

@api_view(["GET"])
@permission_classes([IsAuthenticated])
def getTask(request):
    tasks = Task.objects.all()
    print(tasks)
    return JsonResponse({"tasks":"fetched tasks"})

@api_view(["POST"])
@permission_classes([IsAuthenticated])
def updateTask(request):
    task = Task.objects.get(Name=request.data["Name"])
    task.Description = request.data["Description"]
    task.save()
    return JsonResponse({"msg":"Task Updated"})
@api_view(["GET"])
@permission_classes([IsAuthenticated])
def deleteTask(request):
    task = Task.objects.get(Name=request.data["Name"])
    task.delete()
    return JsonResponse({"msg":"Task Deleted"})

@api_view(["POST"])
def RegisterUser(request):
    User.objects.create_user(username=request.data["username"],password=request.data["password"])
    return JsonResponse({"msg":"User Registered"})

@api_view(["POST"])
def RegisterAdmin(request):
    User.objects.create_superuser(username=request.data["username"],password=request.data["password"])
    return JsonResponse({"msg":"Admin Registered"})

@api_view(["GET"])
@permission_classes([IsAdminUser])
def getUsers(request):
    users = User.objects.all()
    print(request.user.is_authenticated)
    return JsonResponse({"users":"fetched users"})


@api_view(["GET"])
@permission_classes([IsAuthenticated])
def updateUser(request):
    user = User.objects.get(username=request.data["username"])
    user.password = (request.data["password"])
    user.save()
    return JsonResponse({"msg":"User Updated"})

@api_view(["GET"])
@permission_classes([IsAdminUser])
def deleteUser(request):
    user = User.objects.get(username=request.data["username"])
    user.delete()
    return JsonResponse({"msg":"User Deleted"})



@api_view(["POST"])
@permission_classes([IsAuthenticated])
def addTaskOne(request):
    Task.objects.create(Name=request.data["Name"],Description=request.data["Description"])
    return JsonResponse({"msg":"Task Added"})