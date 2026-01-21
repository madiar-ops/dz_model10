from django.shortcuts import render, get_object_or_404, redirect
from datetime import datetime
from .models import Task

def task_list(request):
    tasks = Task.objects.all()
    return render(request, 'tasks/task_list.html', {'tasks': tasks})

def task_detail(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    return render(request, 'tasks/task_detail.html', {'task': task})

def task_create(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description', '')
        Task.objects.create(title=title, description=description)
        return redirect('task_list')
    return render(request, 'tasks/task_create.html')

def task_delete(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    if request.method == 'POST':
        task.delete()
        return redirect('task_list')
    return render(request, 'tasks/task_delete.html', {'task': task})


def task_list(request):
    tasks = [
        {"id": 1, "title": "Сделать ДЗ №22", "done": False, "priority": "high"},
        {"id": 2, "title": "Повторить Django template tags", "done": True, "priority": "low"},
        {"id": 3, "title": "Добавить static файлы", "done": False, "priority": "medium"},
    ]

    context = {
        "page_title": "Список задач",
        "tasks": tasks,
        "now": datetime.now(),
        "user_name": request.GET.get("name", ""),  
    }
    return render(request, "tasks/task_list.html", context)