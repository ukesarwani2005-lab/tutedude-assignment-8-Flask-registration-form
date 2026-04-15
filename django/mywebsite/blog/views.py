from django.shortcuts import render
from django.template.loader import render_to_string
from django.http import Http404,HttpResponseRedirect
from datetime import date
from django.urls  import reverse
from .models import Post
from .forms import CommentForm

"""

{
    "python-intro": "introduction to python",
    "django-basics": "django basics blog posts",
    "python-oops": "object oriented programming with python",
    "regex": "regular expression in python",
    "tkinter":None
}
"""
def Home_page(request):
    latest_blogs=Post.objects.all().order_by()[:2]
   
    return render(request, "blog/index.html",{"l_blogs":latest_blogs})

def blogposts(request):
    blog_details=Post.objects.all()
    return render(request, "blog/allposts.html", {"blog": blog_details})





def blog_post(request, blog):
    post_data = Post.objects.get(slug=blog)
    tag_caption=post_data.tags.all()
    form_data=CommentForm()
    all_comments=post_data.comments.all().order_by("-id")


    if request.method=="POST":
        commented_data=request.POST
        form=CommentForm(commented_data)
        if form.is_valid():
            Comment=form.save(commit=False)
            Comment.post=post_data
            Comment.save()
            return HttpResponseRedirect(reverse("blog-post",args=[blog]))
        return render(request, "blog/posts.html", {
        "post": post_data,"tags":tag_caption,"Comment_form":form_data,"comments":all_comments})
    else:

        if post_data is None:
            raise Http404("Blog not found")

    return render(request, "blog/posts.html", {
        "post": post_data,"tags":tag_caption,"Comment_form":form_data,"comments":all_comments
    })

