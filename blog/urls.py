from django.urls import path
from blog.views import *

urlpatterns = [
    path("", home, name="home"),
    path("category/<int:pk>/", category, name="category"),
    path("articles/<int:pk>/", detail, name="detail"),
    path("comments/<int:pk>/comment/", save_comment, name="comment"),
    path("update/<int:pk>/comment/", update_article, name="update"),
    path("delete/<int:pk>/comment/", delete_article, name="delete"),
    path("add/", add_article, name="add"),
    path("search/", search, name="search"),
    path("signup/", signup, name="signup"),
    path("signin/", signin, name="signin"),
    path("signout/", signout, name="signout"),
]