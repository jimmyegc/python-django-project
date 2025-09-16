from django.db import models

# Create your models here.
class Project(models.Model):
    name = models.CharField(max_length=200)

# 1 'Crear Web'

class Task(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    project = models.ForeignKey(Project, on_delete=models.CASCADE)

# 1 'Descargar Python' 1