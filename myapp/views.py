from django.http import HttpResponse
from django.shortcuts import get_object_or_404, render, redirect
from .models import Project, Task
from .forms import CreateNewTask, CreateNewProject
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
    #tasks = list(Project.objects.values())
    tasks = Task.objects.all()
    return render(request, 'tasks.html', { 'tasks': tasks })

def hello(request, id):    
    return HttpResponse("<h1>Hello world! %s</h1>" % id)

def create_task(request):
    if request.method == "GET":
        return render(request, 'create_task.html', { 'form': CreateNewTask() })
    else:        
        title = request.POST['title']
        description = request.POST['description']        
        Task.objects.create(title = title, description = description, project_id = 1)
        return redirect('tasks')

def create_project(request):
    if request.method == "GET":
        return render(request, 'create_project.html', {
            'form': CreateNewProject() })
    else:
        name = request.POST['name']
        Project.objects.create(name = name)
        return redirect('projects')

def project_detail(request, id):
    print(id)
    project = Project.objects.get(id=id)
    print(project)
    return render(request, 'projects/detail.html')