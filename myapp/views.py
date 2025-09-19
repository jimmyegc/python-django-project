from django.shortcuts import get_object_or_404, render
from django.http import HttpResponse, JsonResponse
from .models import Project, Task

def index(request):
    title = 'Django App'
    return render(request, 'index.html', { 'title': title })

def about(request):
    return render(request, 'about.html')

def projects(request):
    projects = list(Project.objects.values())
    return render(request, 'projects.html', { 'projects': projects})

def tasks(request):    
    #task = get_object_or_404(Task, id=id)
    return render(request, 'tasks.html')

def hello(request, id):    
    return HttpResponse("<h1>Hello world! %s</h1>" % id)


