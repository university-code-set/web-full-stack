from .serializers import StudentSerializer
from .models import Student
from rest_framework.response import Response  # 使用rest-framework自带的响应类
from rest_framework.views import APIView  # API视图
# from django.views.decorators.csrf import csrf_exempt


class StudentView(APIView):
    @staticmethod
    def get(request):
        # 获取模型数据
        instance = Student.objects.all()

        serializer = StudentSerializer(instance=instance, many=True)  # 多个数据需要设置为True

        data = serializer.data

        return Response(data)

    @staticmethod
    def post(request):
        # 获取数据
        data = request.data  # 只有继承了APIView才能这样写

        # 实例化序列器
        serializer = StudentSerializer(data=data)

        # 校验错误
        if not serializer.is_valid():
            return Response({'success': 0, 'errmsg': serializer.errors})

        # 操作数据库
        # 如果实例化序列器的时候传入了instance，那么save就会调用update，否则就会调用create
        serializer.save()  # 创建数据

        return Response({'success': 1}, status=201)

    @staticmethod
    def put(request):
        data = request.data

        instance = Student.objects.get(id=4)

        serializer = StudentSerializer(instance=instance, data=data)

        if not serializer.is_valid():
            return Response({'errmsg': serializer.errors})

        serializer.save()  # 修改数据

        return Response({'success': 1}, status=201)
