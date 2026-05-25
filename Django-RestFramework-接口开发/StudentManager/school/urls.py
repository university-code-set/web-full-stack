from django.urls import path
from .views import *
from rest_framework.routers import SimpleRouter


router = SimpleRouter()
router.register(prefix='course', viewset=CourseModelViewSet, basename='course')

urlpatterns = [

] + router.urls
