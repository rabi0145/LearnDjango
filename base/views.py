from django.shortcuts import render, redirect
from django.http import HttpResponse 
from .models import Todolist

# Create your views here.
def index(request):
    # return HttpResponse('Hello')
    return render(request, 'index.html')

def contact_us(request):
    return HttpResponse('Please contact us through the following contact info:')

def about_us(request):
    return HttpResponse('We are the best dev currently!')

def home(request):
    person = [
    {"name": "Aarav", "age": 22},
    {"name": "Sita", "age": 2},
    {"name": "Rohan", "age": 52},
    {"name": "Ananya", "age": 28},
]

    
    context = {
        "title" : "List of Persons",
        "persons" : person
    }
    return render(request,'home.html',context)

def list(request):
    obj = Todolist.objects
    tasks = obj.all()
    all = tasks.count()
    completed = tasks.filter(is_completed = True).count()
    incomplete = tasks.filter(is_completed = False).count()
    context = {
        "tasks" : tasks,
        "all" : all,
        "complete" : completed,
        "incomplete" : incomplete
    }
    return render(request, 'task.html',context)


def create(request): 
    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description')
        if title == '' and description == '':
            context = {
                "error" : "Both fields are required!"
            } 
            return render(request, 'create.html', context)
        Todolist.objects.create(title = title, description = description)
    return render(request, 'create.html') 


def mark(request, pk):
    task = Todolist.objects.get(pk = pk)
    task.is_completed = True
    task.save()
    return redirect('/task')


def edit(request, pk):
    task = Todolist.objects.get(pk = pk)
    if request.method == 'POST':
        task.title = request.POST.get('title')
        task.description = request.POST.get('description')
        task.save() 
        return redirect('/task/')
    context = {
        "task" : task
    }

    return render(request, 'edit.html', context)


def delete(request, pk):
    task = Todolist.objects.get(pk = pk)
    task.delete()
    return redirect('/task')
    