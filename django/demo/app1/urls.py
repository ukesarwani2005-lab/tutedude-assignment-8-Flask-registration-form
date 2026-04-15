from django.urls import path
from . import views

urlpatterns = [
    path('', views.first_blog, name='first_blog'),
]
