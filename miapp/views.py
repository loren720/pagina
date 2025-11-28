from django.shortcuts import render
from django.http import HttpResponse


def saludo1(request):
    return render(request, 'index.html')

def saludo2(request):
    return render(request, 'index2.html')

