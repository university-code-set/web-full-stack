from rest_framework.viewsets import ModelViewSet
from .models import Course
from .serializers import *


class CourseModelViewSet(ModelViewSet):
    queryset = Course.objects.all()
    serializer_class = CourseModelSerializer

