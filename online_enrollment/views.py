from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages
from .models import studentsid, studentcontact, studentpayment, Feedback, department
from .forms import StudentForm, Student_Payment, Student_Feedback, StudentIdForm, DepartmentForm 

# Authentication Views
def user_register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            username = form.cleaned_data.get('username')
            messages.success(request, f'Account created successfully for {username}! You can now login.')
            return redirect('user_login')
        else:
            for error in form.errors.values():
                messages.error(request, error)
    else:
        form = UserCreationForm()
    
    return render(request, 'register.html', {'form': form})

def user_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            return redirect('dashboard')
        else:
            messages.error(request, 'Invalid username or password')
    
    return render(request, 'login.html')

def user_logout(request):
    logout(request)
    messages.success(request, 'You have been logged out successfully')
    return redirect('user_login')

@login_required(login_url='user_login')
def dashboard(request):
    total_students = studentsid.objects.count()
    total_contacts = studentcontact.objects.count()
    total_payments = studentpayment.objects.count()
    total_feedback = Feedback.objects.count()
    total_departments = department.objects.count()
    
    context = {
        'total_students': total_students,
        'total_contacts': total_contacts,
        'total_payments': total_payments,
        'total_feedback': total_feedback,
        'total_departments': total_departments,
    }
    return render(request, 'dashboard.html', context)

# Student Views
@login_required(login_url='user_login')
def Testing_student(request):
    student = studentsid.objects.all()
    return render(request, 'online_enrollment/base.html', {'Student': student})

@login_required(login_url='user_login')
def add_student_id(request):
    if request.method == 'POST':
        form = StudentIdForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Student added successfully')
            return redirect('Testing_student')
    else:
        form = StudentIdForm()
    return render(request, 'online_enrollment/add_student_id.html', {'form': form})

@login_required(login_url='user_login')
def edit_student_id(request, pk):
    student = get_object_or_404(studentsid, pk=pk)
    if request.method == 'POST':
        form = StudentIdForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            messages.success(request, 'Student updated successfully')
            return redirect('Testing_student')
    else:
        form = StudentIdForm(instance=student)
    return render(request, 'online_enrollment/edit_student_id.html', {'form': form})

@login_required(login_url='user_login')
def delete_student_id(request, pk):
    student = get_object_or_404(studentsid, pk=pk)
    if request.method == 'POST':
        student.delete()
        messages.success(request, 'Student deleted successfully')
        return redirect('Testing_student')
    return render(request, 'online_enrollment/confirm_delete.html', {
        'object': student,
        'object_type': 'Student',
        'cancel_url': 'Testing_student'
    })

@login_required(login_url='user_login')
def Student_contact(request):
    contact = studentcontact.objects.all()
    return render(request, 'online_enrollment/contact.html', {'Contact': contact})

@login_required(login_url='user_login')
def Student_payment(request):
    payment = studentpayment.objects.all()
    return render(request, 'online_enrollment/payment.html', {'Payment': payment})

@login_required(login_url='user_login')
def Student_feedback(request):
    feedback = Feedback.objects.all()
    return render(request, 'online_enrollment/feedback.html', {'Feedback': feedback})

# student feedback

@login_required(login_url='user_login')
def add_feedback(request):
    if request.method == 'POST':
        form = Student_Feedback(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Feedback added successfully')
            return redirect('Student_feedback')
    else:
        form = Student_Feedback()
    return render(request, 'online_enrollment/add_feedback.html', {'form': form})

@login_required(login_url='user_login')
def edit_feedback(request, pk):
    feedback = get_object_or_404(Feedback, pk=pk)
    if request.method == 'POST':
        form = Student_Feedback(request.POST, instance=feedback)
        if form.is_valid():
            form.save()
            messages.success(request, 'Feedback updated successfully')
            return redirect('Student_feedback')
    else:
        form = Student_Feedback(instance=feedback)
    return render(request, 'online_enrollment/edit_feedback.html', {'form': form})

@login_required(login_url='user_login')
def delete_feedback(request, pk):
    feedback = get_object_or_404(Feedback, pk=pk)
    if request.method == 'POST':
        feedback.delete()
        messages.success(request, 'Feedback deleted successfully')
        return redirect('Student_feedback')
    return render(request, 'online_enrollment/confirm_delete.html', {
        'object': feedback,
        'object_type': 'Feedback',
        'cancel_url': 'Student_feedback'
    })

@login_required(login_url='user_login')
def Student_department(request):
    departments = department.objects.all()
    return render(request, 'online_enrollment/department.html', {'Department': departments})

@login_required(login_url='user_login')
def add_department(request):
    if request.method == 'POST':
        form = DepartmentForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Department added successfully')
            return redirect('Student_department')
    else:
        form = DepartmentForm()
    return render(request, 'online_enrollment/add_department.html', {'form': form})

@login_required(login_url='user_login')
def edit_department(request, pk):
    dept = get_object_or_404(department, pk=pk)
    if request.method == 'POST':
        form = DepartmentForm(request.POST, instance=dept)
        if form.is_valid():
            form.save()
            messages.success(request, 'Department updated successfully')
            return redirect('Student_department')
    else:
        form = DepartmentForm(instance=dept)
    return render(request, 'online_enrollment/edit_department.html', {'form': form})

@login_required(login_url='user_login')
def delete_department(request, pk):
    dept = get_object_or_404(department, pk=pk)
    if request.method == 'POST':
        dept.delete()
        messages.success(request, 'Department deleted successfully')
        return redirect('Student_department')
    return render(request, 'online_enrollment/confirm_delete.html', {
        'object': dept,
        'object_type': 'Department',
        'cancel_url': 'Student_department'
    })

#student contact


@login_required(login_url='user_login')
def add_student(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Student added successfully')
            return redirect('Student_contact')
    else:
        form = StudentForm()
    return render(request, 'online_enrollment/add_student.html', {'form': form})

@login_required(login_url='user_login')
def edit_student(request, pk):
    student = get_object_or_404(studentcontact, pk=pk)
    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            messages.success(request, 'Student updated successfully')
            return redirect('Student_contact')
    else:
        form = StudentForm(instance=student)
    return render(request, 'online_enrollment/edit_student.html', {'form': form})

@login_required(login_url='user_login')
def delete_student(request, pk):
    student = get_object_or_404(studentcontact, pk=pk)
    if request.method == 'POST':
        student.delete()
        messages.success(request, 'Student deleted successfully')
        return redirect('Student_contact')
    return render(request, 'online_enrollment/confirm_delete.html', {
        'object': student,
        'object_type': 'Student',
        'cancel_url': 'Student_contact'
    })

#student payment

@login_required(login_url='user_login')
def addstudent_payment(request):
    if request.method == 'POST':
        form = Student_Payment(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Payment added successfully')
            return redirect('Student_payment')
    else:
        form = Student_Payment()
    return render(request, 'online_enrollment/add_payment.html', {'form': form})

@login_required(login_url='user_login')
def delete_payment(request, pk):
    payment = get_object_or_404(studentpayment, pk=pk)
    if request.method == 'POST':
        payment.delete()
        messages.success(request, 'Payment deleted successfully')
        return redirect('Student_payment')
    return render(request, 'online_enrollment/confirm_delete.html', {
        'object': payment,
        'object_type': 'Payment',
        'cancel_url': 'Student_payment'
    })


@login_required(login_url='user_login')
def edit_payment(request, pk):
    student = get_object_or_404(studentpayment, pk=pk)
    if request.method == 'POST':
        form = Student_Payment(request.POST, instance=student)
        if form.is_valid():
            form.save()
            messages.success(request, 'Student updated successfully')
            return redirect('Student_payment')
    else:
        form = Student_Payment(instance=student)
    return render(request, 'online_enrollment/edit_payment.html', {'form': form})