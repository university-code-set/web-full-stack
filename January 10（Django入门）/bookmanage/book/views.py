from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.


def demo(request):

    return HttpResponse('html', status=200)  # 在浏览器显示“html”


def start(request):
    # name = '开始'
    # context = {
    #     'name': name
    # }
    return render(request, 'index.html', status=200)
    # return HttpResponse('hhhhh')


