"""
《原生序列化器操作数据库》
"""
from rest_framework import serializers
from .models import Student
# serializers.Serializer  序列化器
# serializers.ModelSerializer  模型序列化器


class StudentSerializer(serializers.Serializer):
    # 所有需要序列化的数据
    id = serializers.IntegerField(read_only=True)  # 反序列化不要求
    name = serializers.CharField(max_length=10, required=True)  # 反序列化不能为空
    age = serializers.IntegerField()
    sex = serializers.BooleanField(default=False)  # 反序列化时的默认值
    height = serializers.IntegerField()

    # serializer.is_valid()会自动调用以下的方法
    def validate_name(self, attrs):  # validate_字段名
        """校验name字段 attrs就是字段对应的值"""
        if attrs in ['毛泽东']:
            raise serializers.ValidationError('姓名不能为毛泽东')
        return attrs

    def validate_age(self, attrs):
        """校验age字段"""
        if attrs < 0:
            raise serializers.ValidationError('年龄不能小于0')
        return attrs

    def validate(self, attrs):
        """校验所有数据 attrs就是所有字段对应的值"""
        if int(attrs['height']) > 300:
            raise serializers.ValidationError('你是巨人吧')
        return attrs

    # 操作数据库
    def create(self, validated_data):
        """重写父类的方法，增加数据"""
        student = Student.objects.create(**validated_data)
        return student

    def update(self, instance, validated_data):
        """
        重写父类方法，修改数据
        :param instance: 模型类对象
        :param validated_data: 客户端返回的数据
        :return: 操作的模型类对象
        """
        # instance.name = validated_data['name']
        # instance.age = validated_data['age']
        # instance.height = validated_data['height']
        # instance.sex = validated_data['sex']
        for key, value in validated_data.items():
            setattr(instance, key, value)  # instance.key = value
        instance.save()

        return instance
