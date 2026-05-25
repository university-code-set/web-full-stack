from django.db import models


class Teacher(models.Model):
    name = models.CharField(max_length=10)
    age = models.IntegerField()
    subject = models.CharField(max_length=10)

    class Meta:
        db_table = 'teacher_table'
