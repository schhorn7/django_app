from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Student, Course, Enrollment
from .forms import StudentForm, CourseForm, EnrollmentForm

# Home


def home(request):
    total_students = Student.objects.count()
    total_courses = Course.objects.count()
    total_enrollments = Enrollment.objects.count()
    return render(request, 'school/home.html', {
        'total_students': total_students,
        'total_courses': total_courses,
        'total_enrollments': total_enrollments,
    })

# Student


def student_register(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Student registered successfully!')
            return redirect('student_list')
    else:
        form = StudentForm()
    return render(request, 'school/student_form.html', {'form': form, 'title': 'Register Student'})


def student_list(request):
    students = Student.objects.all()
    return render(request, 'school/student_list.html', {'students': students})

# Course


def course_register(request):
    if request.method == 'POST':
        form = CourseForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Course created successfully!')
            return redirect('course_list')
    else:
        form = CourseForm()
    return render(request, 'school/course_form.html', {'form': form, 'title': 'Register Course'})


def course_list(request):
    courses = Course.objects.all()
    return render(request, 'school/course_list.html', {'courses': courses})

# Enrollment


def enroll_student(request):
    if request.method == 'POST':
        form = EnrollmentForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Student enrolled successfully!')
            return redirect('course_students')
    else:
        form = EnrollmentForm()
    return render(request, 'school/enroll_form.html', {'form': form, 'title': 'Enroll Student to Course'})


def course_students(request):
    courses = Course.objects.prefetch_related('enrollments__student').all()
    return render(request, 'school/course_students.html', {'courses': courses})
