from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name="home"),
    path('about/', views.about, name="about"),    
    path('projects/', views.projects, name="projects"),
    path('projects/create_project/', views.create_project, name="create_project"),
    path('tasks/', views.tasks, name="tasks"),
    path('create_task/', views.create_task, name="create_task"),    
    path('hello/<int:id>', views.hello, name="hello"),
]