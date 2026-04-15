from django.urls import path
from . import views

urlpatterns = [
    path('',views.Home_page,name='home'),
    path('allposts', views.blogposts, name='allposts-page'),
    #path('allposts/python-intro',views.python_intro,name='intro'),
    #path('allposts/django-basics',views.django_basics,name='django'),
    #path('allposts/python-oops',views.python_oops,name='oops')
    # dynamic paath segment
    #path('allposts/<blog>',views.blog_post,name='blogposts')
   #path converter
   #path('allposts/<str:blog>',views.blog_post,name='blogposts')
   
    #path('allposts/<int:blog>',views.blog_post_by_number),
    #path('allposts/<str:blog>',views.blog_post,name='blogposts')
    
    #slugs
    path('allposts/<slug:blog>',views.blog_post,name='blog-post')
]
