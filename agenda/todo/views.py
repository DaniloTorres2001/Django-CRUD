from django.shortcuts import render, redirect
from .models import Todo
from .forms import Form


# Create your views here.
def index(request):
    todos = Todo.objects.filter(title__contains = request.GET.get('search',''))
    
    return render(request, 'todo/index.html',{'todos':todos})

def view(request,id):
    todo = Todo.objects.get(id=id)
    return render(request, 'todo/detail.html',{'todo':todo})

def edit(request,id):
    todo = Todo.objects.get(id=id)
    if request.method == 'GET':
        form = Form(instance=todo)
        context={
            'form':form,
            'id':id
        }
        return render(request, 'todo/edit.html',context)
    if request.method == 'POST':
        form = Form(request.POST, instance=todo)
        if form.is_valid():
            form.save()
            return redirect('todo')

def create(request):
    if request.method == 'GET':
        form = Form()
        context={
            'form':form
        }
        return render(request, 'todo/create.html',context)
    if request.method == 'POST':
        form = Form(request.POST)
        if form.is_valid():
            form.save()
            return redirect('todo')


def delete(request,id):
    form = Todo.objects.get(id=id)
    form.delete()
    return redirect('todo')