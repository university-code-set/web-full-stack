from django.db import models


# Create your models here.
class Student(models.Model):
    sex_choice = {
        (0, '女'),
        (1, '男')
    }
    name = models.CharField(max_length=10, null=False, verbose_name="姓名")
    age = models.IntegerField(null=False, verbose_name='年龄')
    sex = models.SmallIntegerField(choices=sex_choice, default=1, verbose_name='性别')
    birthday = models.DateField(verbose_name='出生日期')
    is_delete = models.BooleanField(default=1, verbose_name='逻辑删除')

    class Mate:
        db_table = 'student'
        verbose_name = '学生'

    def __str__(self):
        return self.name


class Teacher(models.Model):
    sex_choice = {
        (0, '女'),
        (1, '男')
    }
    name = models.CharField(max_length=10, null=False, verbose_name="姓名")
    age = models.IntegerField(null=False, verbose_name='年龄')
    sex = models.SmallIntegerField(choices=sex_choice, default=1, verbose_name='性别')
    is_delete = models.BooleanField(default=1, verbose_name='逻辑删除')

    class Mate:
        db_table = 'teacher'
        verbose_name = '教师'

    def __str__(self):
        return self.name


# class Movie(models.Model):
#     choice_pay = {
#         (0, '无需付费内容'),
#         (1, '付费内容')
#     }
#     movie_id = models.CharField(max_length=20, verbose_name='电影id')
#     title = models.CharField(max_length=20, verbose_name='电影名')
#     show_date = models.DateField(verbose_name='上映日期')
#     score = models.DecimalField(decimal_places=1, max_digits=10, max_length=1, verbose_name='电影评分')
#     tags = models.CharField(max_length=40, verbose_name='标签')
#     time_length = models.IntegerField(verbose_name='电影时长')
#     is_pay = models.BooleanField(default=0, choices=choice_pay, verbose_name='是否需要付费')
#     url = models.CharField(max_length=100, verbose_name='电影链接')
#
#     def __str__(self):
#         return self.title



