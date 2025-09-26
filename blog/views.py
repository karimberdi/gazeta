from django.contrib.auth import login, logout
from django.shortcuts import render, redirect
from blog.forms import SignUpForm, SignInForm, CommentForm, ArticleForm
from blog.models import Article, Comment
from django.db.models import Q


def home(request):
    articles = Article.objects.all()
    context = {
        "articles":articles,
        "title":"Barcha habarlar"
    }
    return render(request,"blog/index.html", context)

def category(request, pk):
    articles = Article.objects.filter(category_id=pk)
    context = {
        "articles":articles,
    }
    return render(request, "blog/category.html", context)

def detail(request, pk):
    article = Article.objects.get(pk=pk)
    comments = Comment.objects.filter(article=article).order_by("-created_at")
    context = {
        "article":article,
        "comment_form":CommentForm(),
        "comments":comments
    }
    return render(request, "blog/detail.html", context)

def search(request):
    word = request.GET.get('q')
    articles = Article.objects.filter(Q(title__icontains=word))
    print(word)
    context = {
        "articles":articles,

    }
    context = {
        "articles":articles
    }
    return render(request, "blog/index.html", context)

def save_comment(request, pk):
    form = CommentForm(data= request.POST)
    if form.is_valid():
        comment = form.save(commit=False)
        comment.user = request.user
        comment.article = Article.objects.get(pk=pk)
        comment.save()
    return redirect("detail", pk)

def update_article(request,pk):
    article = Article.objects.get(pk=pk)
    if request.method == "POST":
        form = ArticleForm(data=request.POST,instance=article)
        if form.is_valid():
            article =form.save(commit=False)
            article.user = request.user
            article.save()
            return redirect("detail", pk)
    else:
        form =ArticleForm(instance=article)
    context = {
        "form":form
    }
    return render(request, "blog/article.html", context)

def add_article(request):
    if request.method == "POST":
        form = ArticleForm(data=request.POST)
        if form.is_valid():
            article =form.save(commit=False)
            article.user = request.user
            article.save()
            return redirect("home")
    else:
        form =ArticleForm()
    context = {
        "form":form
    }
    return render(request, "blog/article.html", context)

def delete_article(request, pk):
    article = Article.objects.get(pk=pk)
    article.delete()
    return redirect("home")

def signup(request):
    if request.method == "POST":
        form = SignUpForm(data=request.POST)
        if form.is_valid():
            user = form.save()
            return redirect("signin")
    else:
        form = SignUpForm()
    context = {
        "form":form
    }
    return render(request,"blog/signup.html", context)

def signin(request):
    if request.method == "POST":
        form = SignInForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect("home")
    else:
        form = SignInForm()
    context = {
        "form":form
    }
    return render(request, "blog/signup.html", context)

def signout(request):
    logout(request)
    return redirect("signin")

