from django.shortcuts import render
from .models import Post

def home(request):
    posts = Post.objects.all()
    return render(request, 'home.html', {'posts': posts})

from django.shortcuts import render
from .models import Post

def home(request):
    query = request.GET.get('q')   # search input

    if query:
        posts = Post.objects.filter(title__icontains=query)
    else:
        posts = Post.objects.all()

    return render(request, 'home.html', {'posts': posts})

from django.shortcuts import render

def create_post(request):
    return render(request, 'create_post.html')