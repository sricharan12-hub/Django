from django.db import models

class Task(models.Model):
    Name = models.TextField(null=False);
    Description = models.TextField(null=False);
    




