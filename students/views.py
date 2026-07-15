from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Student
from . import forms

# Create your views here.
def students_home(request):
    student_count =  Student.objects.count()
    return render(request, 'students/students_home.html', {'student_count' : student_count})

def students_list(request):
    students = Student.objects.all()

    search = request.GET.get("search")
    course = request.GET.get("course")
    sort_by = request.GET.get("sort_by")

    allowed_sorts = {
    "name",
    "-name",
    "roll_no",
    "-roll_no",
    "created_at",
    "-created_at",
}

    if search:
        students = students.filter(name__icontains=search)
    
    if course:
        students = students.filter(course__icontains=course)
    
    if sort_by in allowed_sorts:
        students = students.order_by(sort_by)

    context = {
        "students" : students,
        "search" : search,
        "course" : course,
        "sort_by" : sort_by
    }
    return render(request, 'students/students_list.html', context)

def students_add(request):
    if request.method == "POST":
        form = forms.StudentForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Student Added Successfully")
            return redirect('students:students-list')
    else:
        form = forms.StudentForm()
    return render(request, 'students/students_add.html', {'form' :form})


def students_update(request, pk):
    student =  get_object_or_404(Student, pk=pk)

    if request.method == "POST":
        form = forms.StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            messages.success(request, "Student Updated Successfully")
            return redirect('students:students-list')
    else:
        form = forms.StudentForm(instance=student)
    return render(request, 'students/students_update.html', {'form' : form, 'student' : student})

def students_delete(request, pk):
    student =  get_object_or_404(Student, pk=pk)

    if request.method == "POST":
        student.delete()
        messages.success(request, "Student Deleted Successfully")
        return redirect('students:students-list')
    return render(request, 'students/students_list.html')