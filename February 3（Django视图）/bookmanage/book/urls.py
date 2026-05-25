from django.urls import path
from . import views

urlpatterns = [
    # path(route, view, kwargs, name)
    # route是一个匹配url的准则（类似正则表达式），依次匹配列表中的项，直到找到匹配的项
    # name是给url起别名
    path('', views.index, name="index"),
]
