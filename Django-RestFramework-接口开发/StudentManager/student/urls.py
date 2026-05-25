from django.urls import path
from .views import *


app_name = 'student'
urlpatterns = [
    path('api/student', StudentView.as_view())
]
