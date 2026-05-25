from rest_framework.views import APIView
from rest_framework.response import Response
from .serializers import TeacherModelSerializer
from .models import Teacher


class TeacherView(APIView):
    @staticmethod
    def get(request):
        # request.query_params  相当于Django的request.GET
        # request._request  相当于Django的request
        instance = Teacher.objects.all()
        serializer = TeacherModelSerializer(instance=instance, many=True)

        data = serializer.data

        return Response(data, status=200)

    @staticmethod
    def post(request):
        data = request.data

        serializer = TeacherModelSerializer(data=data)

        if not serializer.is_valid():
            return Response({'success': 0, 'errmsg': serializer.errors})

        serializer.save()

        return Response({'success': 1})

    @staticmethod
    def put(request):
        data = request.data
        instance = Teacher.objects.get(id=2)
        serializer = TeacherModelSerializer(instance=instance, data=data)
        if not serializer.is_valid():
            return Response({'errmsg': serializer.errors})
        serializer.save()

        return Response({'success': 1})

