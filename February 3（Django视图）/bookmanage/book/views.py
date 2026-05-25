from django.shortcuts import render
from django.http import HttpResponse
from django.urls import reverse  # 导入反解析模块

# Create your views here.


def index(request):
    return HttpResponse("哈哈哈")
