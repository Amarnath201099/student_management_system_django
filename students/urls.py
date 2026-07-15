from django.urls import path
from . import views 

app_name = 'students'

urlpatterns = [
    path('', views.students_home, name='students-home'),
    path('students-list/', views.students_list, name='students-list'),
    path('students-add/', views.students_add, name='students-add'),
    path('students-update/<int:pk>/', views.students_update, name='students-update'),
    path('students_delete/<int:pk>/', views.students_delete, name='students-delete')

]
