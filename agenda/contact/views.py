from django.shortcuts import render
from . import models
from .forms import Form
from django.http import HttpResponse
from django.contrib import messages
from django.shortcuts import redirect

# Create your views here.
def index(request):
    

    if (request.GET.get('search')):
        contactos = models.Contact.objects.filter(name__icontains=request.GET.get('search'))
        return render(request,'contact/index.html', {'contactos': contactos})

    contactos = models.Contact.objects.all()
    return render(request,'contact/index.html', {'contactos': contactos})


def view(request, id):
    contact = models.Contact.objects.get(id=id)
    context = {
        'contact':contact
    }
    return render(request, 'contact/detail.html', context)

def edit(request, id):
    contact = models.Contact.objects.get(id=id)
    if (request.method == 'GET'):
        form = Form(instance=contact)
        context = {
            'form': form,
            'id': id,
        }
        return render(request, 'contact/edit.html', context)
    
    if(request.method == 'POST'):
        form = Form(request.POST ,instance=contact)
        
        if form.is_valid():
            form.save()
        context = {
            'form': form,
            'id': id,
        }
        messages.success(request, 'Contacto actualizado')
        return render (request, 'contact/edit.html',context )
        
def create(request):
    if request.method == 'GET':
        form = Form()
        context = {
            'form': form
        }
        return render (request, 'contact/create.html',context )
    
    if request.method == 'POST':
        form = Form(request.POST)
        if form.is_valid():
            form.save()
        messages.success(request, 'Contacto creado con éxito')
        return redirect('contact')
    
def delete(request, id):
    contact = models.Contact.objects.get(id=id)
    contact.delete()
    messages.success(request, 'Contacto eliminado')
    return redirect('contact')