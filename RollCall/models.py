from django.db import models


class ClassRoom(models.Model):
    class_name = models.CharField(max_length=10, unique=True)


    def __str__(self):
        return self.class_name


class Student(models.Model):
    first_name = models.CharField(max_length=30)
    last_name = models.CharField(max_length=30)
    class_name = models.ForeignKey(ClassRoom, on_delete=models.CASCADE, related_name='students'
                                       )
    def __str__(self):
        return self.first_name + ' ' + self.last_name


class Attendance(models.Model):
    class_name = models.ForeignKey(ClassRoom, on_delete=models.CASCADE, related_name='attendances')
    date = models.DateField(auto_now_add=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('class_name', 'date')

    def __str__(self):
        return str(self.class_name) + ' ' + str(self.date)



class AttendanceItem(models.Model):
    attendance = models.ForeignKey(
        Attendance,
        on_delete=models.CASCADE,
        related_name='items'
    )
    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE
    )
    is_present = models.BooleanField(default=True)

    def __str__(self):
        status = "حاضر" if self.is_present else "غایب"
        return f"{self.student} - {status}"
