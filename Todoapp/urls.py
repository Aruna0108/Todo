from django.urls import path
from  .import views
urlpatterns=[
    path('',views.Tasklist,name='tasklist'),
    path('createtask',views.createtask,name='createtask'),
    path('updatetask/<int:task_id>/',views.updatetask,name='updatetask'),
    path('taskdetail/<int:task_id>/',views.Taskdetail,name='taskdetail'),
    path('delete/<int:task_id>/',views.Taskdelete,name='taskdelete')
    ]