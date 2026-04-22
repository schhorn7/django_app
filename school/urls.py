from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('students/register/', views.student_register, name='student_register'),
    path('students/', views.student_list, name='student_list'),
    path('courses/register/', views.course_register, name='course_register'),
    path('courses/', views.course_list, name='course_list'),
    path('enroll/', views.enroll_student, name='enroll_student'),
    path('course-students/', views.course_students, name='course_students'),
]
