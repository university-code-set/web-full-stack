from django.db import models


class Student(models.Model):
    SEX_BOX = (
        (0, '女'),
        (1, '男')
    )

    name = models.CharField('学生姓名', max_length=10)
    age = models.IntegerField('年龄')
    sex = models.BooleanField('性别', default=True, choices=SEX_BOX)
    height = models.IntegerField('身高')

    class Meta:
        db_table = 'student_table'
