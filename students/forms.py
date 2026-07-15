from django import forms 
from . import models

class AddStudent(forms.ModelForm):
    class Meta:
        model = models.Student
        fields = ['name', 'roll_no', 'course', 'email']