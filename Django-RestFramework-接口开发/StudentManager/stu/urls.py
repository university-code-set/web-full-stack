from django.urls import path
from .views import *


app_name = 'stu'
urlpatterns = [
    path('api/stu', StudentGenericView.as_view()),
    path('api/mixin', StudentMixinView.as_view()),
    path('api/mixin/<int:pk>', StudentInfoMixinView.as_view())
]
