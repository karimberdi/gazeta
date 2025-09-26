from django.contrib.auth.models import AbstractUser
from django.db import models
from config.settings import AUTH_USER_MODEL

class CustomUser(AbstractUser):
    age = models.IntegerField(blank=True, null=True)
    address = models.CharField(max_length=250, blank=True, null=True)

class Category(models.Model):
    title = models.CharField(max_length=30)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Category"
        verbose_name_plural = "Categories"

class Article(models.Model):
    title = models.CharField(max_length=250, unique=True)
    info = models.TextField()
    image = models.ImageField(upload_to="images/", blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, null=True)
    user = models.ForeignKey(AUTH_USER_MODEL, on_delete=models.CASCADE, null=True)

    def __str__(self):
        return self.title

    def get_image(self):
        try:
            return self.image.url
        except:
            return "https://thumb.ac-illust.com/b1/b170870007dfa419295d949814474ab2_t.jpeg"

class Comment(models.Model):
    title = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    user = models.ForeignKey(AUTH_USER_MODEL, on_delete=models.CASCADE)
    article = models.ForeignKey(Article, on_delete=models.CASCADE)


    def __str__(self):
        return self.title