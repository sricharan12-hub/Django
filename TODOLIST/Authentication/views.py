from django.shortcuts import render
from .models import Task
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse
from django.contrib.auth import authenticate, logout
from rest_framework.decorators import api_view,permission_classes
from rest_framework.permissions import IsAuthenticated,IsAdminUser,AllowAny
from django.contrib.auth.models import User
from .serializers import TaskSerializer



@api_view(["GET"])
def Checking(request):
    isauthenticated = (request.user.is_authenticated)
    print(isauthenticated);
    return JsonResponse({"msg":"checking"})


@api_view(["POST"])
def addTask(request):
    Task.objects.create(Name=request.data["Name"],Description=request.data["Description"])
    return JsonResponse({"msg":"Task Added"})

@api_view(["GET"])
def getTask(request):
    tasks = Task.objects.all()
    print(tasks)
    return JsonResponse({"tasks":"fetched tasks"})

@api_view(["POST"])
def updateTask(request):
    task = Task.objects.get(Name=request.data["Name"])
    task.Description = request.data["Description"]
    task.save()
    return JsonResponse({"msg":"Task Updated"})
@api_view(["POST"])
def deleteTask(request):
    task = Task.objects.get(Name=request.data["Name"])
    task.delete()
    return JsonResponse({"msg":"Task Deleted"})

@api_view(["POST"])
@permission_classes([AllowAny])
def RegisterUser(request):
    # UserName = (request.data["username"])
    # Password = ((request.data["password"]))
    # if (UserName.strip()=="" or Password.strip()==""):
    #     return JsonResponse({"msg":"fill the details"})
    # if (len(UserName)<5):
    #     return JsonResponse({"Msg":"username length should be more than 5"})
    # if (len(Password)<5):
    #     return JsonResponse({"Msg":"password length should be more than 5"})
    # User.objects.create_user(username=UserName,password=Password)
    # print(request.data)
    serializer = TaskSerializer(data=request.data)
    if serializer.is_valid():
        # print(serializer)
        print("okay")
    # print(serializer.errors)
    
    return JsonResponse({"msg":serializer.errors})

@api_view(["POST"])
@permission_classes([AllowAny])
def RegisterAdmin(request):
    User.objects.create_superuser(username=request.data["username"],password=request.data["password"])
    return JsonResponse({"msg":"Admin Registered"})

@api_view(["GET"])
@permission_classes([IsAdminUser])
def getUsers(request):
    users = User.objects.all()
    # print(request.user.is_authenticated)
    serializer = TaskSerializer(users, many=True)
    return JsonResponse({"users":serializer.data})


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

