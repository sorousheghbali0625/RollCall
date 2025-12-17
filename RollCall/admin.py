from django.contrib import admin
from .models import *

admin.site.register(ClassRoom)
admin.site.register(Student)
admin.site.register(Attendance)
admin.site.register(AttendanceItem)