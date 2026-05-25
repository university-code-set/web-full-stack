"""
用ModelSerializer实现接口开发
"""
from rest_framework import serializers
from .models import Teacher


class TeacherModelSerializer(serializers.ModelSerializer):
    # 若继承ModelSerializer，那么必须声明Meta
    class Meta:
        model = Teacher
        fields = ['name', 'age', 'subject']  # '__all__'代表获取所有字段，不能用列表包含
        read_only_filed = ['id']  # 只读字段
        # 为字段名添加额外选项
        extra_kwargs = {
            'age': {
                'min_value': 0
            }
        }
