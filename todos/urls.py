from django.urls import path
from . import views

urlpatterns = [
    path('todos/', views.list_todo_create, name='list_todo_create'),
    path('todos/<int:pk>/', views.todo_detail, name='todo_detail')
]
