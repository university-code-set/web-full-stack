from django.shortcuts import render, HttpResponse
# Create your views here.


def index(request):
    context = {
        'city': "广西",
        'more': {
            "name": '先杀我队友',
            'age': 18
        },
        'alist': [1, 3, 4]
    }
    return render(request, 'index.html', context)
