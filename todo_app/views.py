from django.shortcuts import render,redirect

from django.views.generic import View,UpdateView
from django.shortcuts import get_object_or_404

from todo_app.forms import TaskForm

from django.urls import reverse_lazy


from todo_app.models import Usermodel


# Create your views here.

class Add_task(View):
    
    def get(self,request):
        
        form=TaskForm()
        
        return render(request,"task_add.html",{"form":form})
    
    def post(self,request):
        
        print(request.POST)
        
        form=TaskForm(request.POST)
        
       
        if form.is_valid():
            
            print(form.cleaned_data)
            
            task=form.save(commit=False)
            
            task.user=request.user
            
            task.save()
            
            return redirect("home")        
#listtasks


class Task_list(View):
    
    def get(self,request):
        
        task=Usermodel.objects.filter(user=request.user)
        
        
        return render(request,"task_list.html",{"task":task})
    
    
    
class Updatetask(UpdateView):
    
    model=Usermodel
    
    form_class=TaskForm
    
    template_name="task_update.html"
    
    success_url=reverse_lazy("home")
    
    
    def get_queryset(self):
        return Usermodel.objects.filter(user=self.request.user)
    
    
class Task_delete(View):
    
    def get(self,request,**kwargs):
        
        id=kwargs.get("pk")
        
        task=Usermodel.objects.get(id=id)
        
        task.delete()
        
        return redirect('home')
    
    
    
class Taskcomplete(View):
    
    def get(self,request,**kwargs):
        
        id=kwargs.get("pk")
        
        task=get_object_or_404(Usermodel,id=id,user=request.user)
        
        task.is_completed=True
        
        task.save()
        
        return redirect("home")
    
    

            
            
        
        
