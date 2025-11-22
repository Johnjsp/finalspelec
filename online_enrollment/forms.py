from django import forms
from .models import studentcontact, studentpayment, Feedback, department, studentsid
from django.contrib.auth.models import User
from django.contrib.auth.forms import AuthenticationForm

class RegistrationForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)
    confirm_password = forms.CharField(widget=forms.PasswordInput)

    class Meta:
        model = User
        fields = ['username', 'email', 'password']

    def clean(self):
        cleaned_data = super().clean()
        p1 = cleaned_data.get("password")
        p2 = cleaned_data.get("confirm_password")

        if p1 != p2:
            raise forms.ValidationError("Passwords do not match.")


class StudentIdForm(forms.ModelForm):
    class Meta:
        model = studentsid
        fields = '__all__'


class StudentForm(forms.ModelForm):
    class Meta:
        model = studentcontact
        fields = '__all__'


class Student_Payment(forms.ModelForm):
    class Meta:
        model = studentpayment
        fields = '__all__'
        


class Student_Feedback(forms.ModelForm):
    class Meta:
        model = Feedback
        fields = '__all__'
        


class DepartmentForm(forms.ModelForm):
    class Meta:
        model = department
        fields = '__all__'