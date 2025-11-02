from django.db import models
from user_app.models import User
# Create your models here.

class Usermodel(models.Model):
   
   category_choices=[
       ('Low','Low'),
       ('High','High')
   ]
   
   
   user=models.ForeignKey(User, on_delete=models.CASCADE)
   
   task_name=models.CharField(max_length=50)
   
   priority=models.CharField(max_length=50,choices=category_choices)
   
   description=models.TextField(blank=True,null=True)
   
   created_date=models.DateTimeField(auto_now_add=True)
   
   is_completed=models.BooleanField(default=False)
   
   due_date=models.DateTimeField(blank=True,null=True)