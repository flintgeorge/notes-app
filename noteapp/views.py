from django.shortcuts import render,redirect
from .models import note

def home(request):
    items=note.objects.all()
    return render(request,'index.html', {'items': items})

def add_note(request):
    if request.method=='POST':
        a=request.POST.get('description')
        note.objects.create(description=a)
        return redirect('home')
    return render(request,'add_note.html')
def delete_note(request,id):
    a=note.objects.filter(id=id)
    a.delete()
    return redirect('home')
def edit_note(request,id):
    a=note.objects.get(id=id)
    if request.method=='POST':
        a.description=request.POST.get('description')
        a.save()
        return redirect('home')
    return render(request,'edit_note.html',{'a':a})
