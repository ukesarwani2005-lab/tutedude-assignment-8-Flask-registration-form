from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def first_blog(request):
    return HttpResponse("📝 This is my FIRST BLOG using Django!")
