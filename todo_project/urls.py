"""
URL configuration for todo_project project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from user_app.views import UserregisterView,LoginView,LogoutView,BaseView
from todo_app.views import *  # noqa: F403

urlpatterns = [
    path('admin/', admin.site.urls),
    path('signup/',UserregisterView.as_view(),name="signup"),
    path('signin/',LoginView.as_view(),name="login"),
    path('logout/',LogoutView.as_view(),name="logout"),
    path('add/',Add_task.as_view(),name="add"),
    path('list/',Task_list.as_view(),name="list"),
    path('upd/<int:pk>',Updatetask.as_view(),name="update"),
    path('',BaseView.as_view(),name="home"),
    path('del/<int:pk>',Task_delete.as_view(),name="delete"),
    path('complete/<int:pk>',Taskcomplete.as_view(),name="complete"),
    
]
