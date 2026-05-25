from rest_framework.generics import GenericAPIView  # 通用视图类
# from rest_framework import mixins  # 拓展类
from rest_framework.viewsets import *
from rest_framework.mixins import *
from rest_framework.generics import ListAPIView
from .serializers import StudentModelSerializer, Student
from rest_framework.response import Response


# Create your views here.
class StudentGenericView(GenericAPIView):
    queryset = Student.objects.all()
    serializer_class = StudentModelSerializer

    def get(self, request):
        instance = self.get_queryset()  # 相当于self.queryset

        serializer = self.get_serializer(instance=instance, many=True)  # 相当于self.serializer_class

        return Response(serializer.data)

    def post(self, request):
        data = request.data

        serializer = self.get_serializer(data=data)

        if not serializer.is_valid():
            return Response({'errmsg': serializer.errors})

        serializer.save()

        return Response({'success': 1})


class StudentMixinView(GenericAPIView, ListModelMixin, CreateModelMixin):
    queryset = Student.objects.all()
    serializer_class = StudentModelSerializer

    def get(self, request):
        """获取全部信息"""
        return self.list(request)

    def post(self, request):
        """添加信息"""
        return self.create(request)


class StudentInfoMixinView(GenericAPIView, RetrieveModelMixin, UpdateModelMixin, DestroyModelMixin):
    queryset = Student.objects.all()
    serializer_class = StudentModelSerializer

    def put(self, request, pk):
        return self.update(request, pk)

    def get(self, request, pk):
        return self.retrieve(request, pk)

    def delete(self, request, pk):
        return self.destroy(request, pk)


class StudentGenericAPIView(ListAPIView):  # ListAPIView = ListModelMixin + GenericAPIView
    queryset = Student.objects.all()
    serializer_class = StudentModelSerializer
    # 自带get方法，无需再写，除非有特殊需求
