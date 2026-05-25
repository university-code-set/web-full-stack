"""
忽略红色下划线
"""
from rest_framework import serializers
from school.models import *


class TeacherModelSerializer(serializers.ModelSerializer):
    class Meta:
        model = Teacher
        fields = '__all__'


class StudentModelSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = '__all__'


class AchievementModelSerializer(serializers.ModelSerializer):
    class Meta:
        model = Achievement
        fields = '__all__'


class CourseModelSerializer(serializers.ModelSerializer):
    # teacher = TeacherModelSerializer()  # 再次序列化外键对应的模型类
    teacher_name = serializers.CharField(source='teacher.name')  # 额外添加字段，source='外键名.字段名'

    class Meta:
        model = Course
        # fields = '__all__'
        exclude = ['id']
