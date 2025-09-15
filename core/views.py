from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def hello(request):
    return HttpResponse("Hello, EVSU!")
def home(request):
    return render(request, "home.html", {"title": "Home"})
def about(request):
    context = {
        'name': 'Mark William Brua',
        'student_id' : '2023-09124'
    }
    return render(request, "about.html", context)