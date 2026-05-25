from django.db import models
from student.models import Student
from teacher.models import Teacher


class Course(models.Model):
    title = models.CharField(max_length=10)
    teacher = models.ForeignKey(Teacher, on_delete=models.CASCADE, db_constraint=False)  # 取消外键检查

    class Meta:
        db_table = 'course_table'


class Achievement(models.Model):
    score = models.DecimalField(default=0, max_digits=3, decimal_places=2)
    student = models.ForeignKey(Student, on_delete=models.CASCADE, db_constraint=False)
    course = models.ForeignKey(Course, on_delete=models.CASCADE, db_constraint=False)
    create_time = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'achievement_table'
