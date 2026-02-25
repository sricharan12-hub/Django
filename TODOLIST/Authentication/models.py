from django.db import models

class Task(models.Model):
    Name = models.CharField(null=False,max_length=10)
    Description = models.CharField(null=False,max_length=10)
    




