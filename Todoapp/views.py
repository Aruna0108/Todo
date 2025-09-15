from django.shortcuts import render,redirect,get_object_or_404
from .models import Task
from .forms import TaskForm
def Tasklist(request):
    task=Task.objects.all()
    return render(request,'index.html',{'task':task})

def createtask(request):
    if request.method=='POST':
        form=TaskForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('tasklist')
    else:
        form=TaskForm()
    return render(request,'Createtask.html',{'form':form})  

def updatetask(request,task_id):
    task=get_object_or_404(Task,id=task_id)
    if request.method=='POST':
        form=TaskForm(request.POST,instance=task)
        if form.is_valid():
           form.save()
           return redirect('tasklist')
    else:
        form=TaskForm(instance=task)
        return render(request,'Updatetask.html',{'form':form})


def Taskdetail(request,task_id):
    task=Task.objects.get(id=task_id)
    return render(request,'Taskdetail.html',{'task':task})

def Taskdelete(request,task_id):
    task=Task.objects.filter(id=task_id).delete()
    return redirect('tasklist')

    
                

# Create your views here.
