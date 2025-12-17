from django.contrib.auth.mixins import LoginRequiredMixin
from django.views import View
from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import *
from django.contrib.auth.models import User
from django.contrib.auth import login, logout, authenticate
from .models import ClassRoom, Attendance, Student, AttendanceItem
import datetime

class HomePageView(View):
    def get(self, request):
        class_room_1 = ClassRoom.objects.get(class_name='91')
        class_room_2 = ClassRoom.objects.get(class_name='92')
        class_room_3 = ClassRoom.objects.get(class_name='93')
        return render(request, 'RollCall/home.html',
        {'class_room_1': class_room_1,
                'class_room_2': class_room_2,
                'class_room_3': class_room_3})


class TeacherLoginView(View):
    form_class = TeacherLoginForm

    def get(self, request):
        form = self.form_class()
        return render(request, 'RollCall/login.html', {'form': form})

    def post(self, request):
        form = self.form_class(request.POST)
        if form.is_valid():
            cd = form.cleaned_data
            user = authenticate(username=cd['username'], password=cd['password'])
            if user is not None:
                login(request, user)
                messages.success(request, 'You are logged in', 'success')
                return redirect('RollCall:home')
            messages.error(request, 'نام کاربری یا رمز عبور نادرست است', 'danger')
        return render(request, 'RollCall/home.html')


class TeacherLogoutView(LoginRequiredMixin, View):
    def get(self, request):
        logout(request)
        messages.success(request, 'با موفقیت خارج شدید', 'success')
        return redirect('RollCall:home')



class ClassDetailView(LoginRequiredMixin, View):
    def get(self, request, class_name):
        attendances = Attendance.objects.filter(class_name__class_name=class_name)
        classes = ClassRoom.objects.get(class_name=class_name)

        return render(request, 'RollCall/ClassDetail.html', {'attendances': attendances, 'classes': classes})


class RollCallDetailView(View):
    def get(self, request, class_name, date):
        absents = AttendanceItem.objects.filter(
            attendance__class_name__class_name=class_name,
            attendance__date=date,
            is_present=False
        ).select_related('student')
        return render(request, 'RollCall/RollCallDetail.html',{'absents': absents})


class RollCallCreateView(View):
    def get(self, request, class_name):
        classroom = ClassRoom.objects.get(class_name=class_name)
        students = Student.objects.filter(class_name=classroom)
        return render(request, 'RollCall/rollcall_form.html', {
            'classroom': classroom,
            'students': students
        })

    def post(self, request, class_name):
        classroom = ClassRoom.objects.get(class_name=class_name)
        today = datetime.date.today()

        # ✅ چک درست
        if Attendance.objects.filter(class_name=classroom, date=today).exists():
            messages.error(
                request,
                'برای امروز قبلاً حضور و غیاب این کلاس ثبت شده است ❌'
            )
            return redirect('RollCall:class_detail', class_name=class_name)

        # ✅ ساخت Attendance با تاریخ
        attendance = Attendance.objects.create(
            class_name=classroom,
            date=today
        )

        absent_ids = request.POST.getlist('absent_students')
        students = Student.objects.filter(class_name=classroom)

        for student in students:
            AttendanceItem.objects.create(
                attendance=attendance,
                student=student,
                is_present=str(student.id) not in absent_ids
            )

        return redirect(
            'RollCall:rollcall_detail',
            class_name=class_name,
            date=attendance.date
        )