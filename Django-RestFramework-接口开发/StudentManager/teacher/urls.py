from django.urls import path
from .views import *

urlpatterns = [
    path('api/teacher', TeacherView.as_view())
]
