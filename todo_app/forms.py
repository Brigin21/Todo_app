from django import forms

from todo_app.models import Usermodel



class TaskForm(forms.ModelForm):
   
   class Meta:
       model =Usermodel
       fields = ["task_name","description","due_date",]
