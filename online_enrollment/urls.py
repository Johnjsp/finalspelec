from django.urls import path
from . import views

urlpatterns = [
    # Authentication URLs
    path('', views.user_login, name='user_login'),
    path('login/', views.user_login, name='user_login'),
    path('register/', views.user_register, name='user_register'),
    path('logout/', views.user_logout, name='user_logout'),
    path('dashboard/', views.dashboard, name='dashboard'),
    
    # Student URLs (studentsid model)
    path('Testing_student/', views.Testing_student, name='Testing_student'),
    path('add_student_id/', views.add_student_id, name='add_student_id'),
    path('edit_student_id/<int:pk>/', views.edit_student_id, name='edit_student_id'),
    path('delete_student_id/<int:pk>/', views.delete_student_id, name='delete_student_id'),
    
    # Student Contact URLs (studentcontact model)
    path('Student_contact/', views.Student_contact, name='Student_contact'),
    path('add_student/', views.add_student, name='add_student'),
    path('edit_student/<int:pk>/', views.edit_student, name='edit_student'),
    path('delete_student/<int:pk>/', views.delete_student, name='delete_student'),
    
    # Payment URLs
    path('Student_payment/', views.Student_payment, name='Student_payment'),
    path('add_payment/', views.addstudent_payment, name='add_payment'),
    path('edit_payment/<int:pk>/', views.edit_payment, name='edit_payment'),
    path('delete_payment/<int:pk>/', views.delete_payment, name='delete_payment'),
    
    # Feedback URLs
    path('Student_feedback/', views.Student_feedback, name='Student_feedback'),
    path('add_feedback/', views.add_feedback, name='add_feedback'),
    path('edit_feedback/<int:pk>/', views.edit_feedback, name='edit_feedback'),
    path('delete_feedback/<int:pk>/', views.delete_feedback, name='delete_feedback'),
    
    # Department URLs
    path('Student_department/', views.Student_department, name='Student_department'),
    path('add_department/', views.add_department, name='add_department'),
    path('edit_department/<int:pk>/', views.edit_department, name='edit_department'),
    path('delete_department/<int:pk>/', views.delete_department, name='delete_department'),
]