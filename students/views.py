from django.shortcuts import render, redirect
from .models import Student
from . import forms

# Create your views here.
def students_home(request):
    student_count =  Student.objects.count()
    return render(request, 'students/students_home.html', {'student_count' : student_count})

def students_list(request):
    students = Student.objects.all()
    return render(request, 'students/students_list.html', {'students' : students})

def students_add(request):
    if request.method == "POST":
        form = forms.AddStudent(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('students:students-list')
    else:
        form = forms.AddStudent()
    return render(request, 'students/students_add.html', {'form' :form})