from django.shortcuts import render, get_object_or_404, redirect
from django.http import JsonResponse, HttpResponse
from .form import PostForm
from .models import Post

def hello(request):
    return HttpResponse("Hello Django")


def about(request):
    return HttpResponse("<h1>About Page</h1><p>This is Django</p>")

def json_view(request):
    data = {"status": "ok", "message": "Hello JSON"}
    return JsonResponse(data)

 


def create_post(request):
    if request.method == "POST":
        form = PostForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("/posts/")
    else:
        form = PostForm()
    return render(request, "blog/create_post.html", {"form": form})


def post_list(request):
    posts = Post.objects.all()
    return render(request, "blog/post_list.html", {"posts": posts})

def post_detail(request, pk):
    post = get_object_or_404(Post, pk=pk)
    return render(request, "blog/post_detail.html", {"post": post})

def post_create(request):
    if request.method == "POST":
        form = PostForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("post_list")
    else:
        form = PostForm()
    return render(request, "blog/create_post.html", {"form": form})

