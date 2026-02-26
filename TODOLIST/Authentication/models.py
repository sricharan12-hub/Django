from django.db import models
from django.contrib.auth.models import User

class Task(models.Model):
    Name = models.CharField(null=False,max_length=10)
    Description = models.CharField(null=False,max_length=10)
    user = models.ForeignKey(User,on_delete=models.CASCADE,null=False)

    


