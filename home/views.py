from django.shortcuts import render
from django.http import HttpResponse

def home(request):
    """Home page view"""
    context = {
        'title': 'Welcome to My Django Website',
        'message': 'This is a simple Django website built with modern design principles.',
    }
    return render(request, 'home/index.html', context)

def about(request):
    """About page view"""
    context = {
        'title': 'About Us',
        'message': 'Learn more about our Django website.',
    }
    return render(request, 'home/about.html', context)
