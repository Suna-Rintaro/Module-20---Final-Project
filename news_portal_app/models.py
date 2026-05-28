from django.db import models
from django.contrib.auth.models import User
from django.urls import reverse

# Create your models here.
class Author(models.Model):
    user=models.OneToOneField(User, on_delete=models.CASCADE)
    user_rating=models.FloatField(default=0.0)
    #--
    def __str__(self):
        return self.user.username

    def update_rating(self):
        #Рейтинг постов
        posts_rank=0
        for i in self.post_set.all():
            posts_rank+=i.post_rating
        posts_rank=posts_rank*3
        #Рейтинг комментов автора
        author_comments_rank=0
        for i in self.user.comment_set.all():
            author_comments_rank+=i.comment_rating
        #Рейтинг комментов к статьям автора
        comments_under_posts_rank=0
        for i in self.post_set.all():
            for j in i.comment_set.all():
                comments_under_posts_rank+=j.comment_rating
        #Итоговый рейтинг автора
        self.user_rating=posts_rank+author_comments_rank+comments_under_posts_rank
        self.save()

class Category(models.Model):
    name_category= models.CharField(max_length=200, unique=True)
    def __str__(self):
        return self.name_category.title()

SELECTION=[('article','Статья'),('news','Новость')]

class Post(models.Model):
    article_or_news=models.CharField(max_length=7, choices=SELECTION)
    creation_time=models.DateTimeField(auto_now_add=True)
    title=models.CharField(max_length=200)
    text=models.TextField()
    post_rating=models.FloatField(default=0.0)
    # --
    author=models.ForeignKey(Author, on_delete=models.CASCADE)
    category=models.ManyToManyField(Category, through='PostCategory')

    def like(self):
        self.post_rating+=1
        self.save()
    def dislike(self):
        self.post_rating-=1
        self.save()
    def preview(self):
        return self.text[:124]+'...'
    def __str__(self):
        return f'{self.title.title()}: {self.text[:20]}'
    def get_absolute_url(self):
        return reverse('post_detail', args=[str(self.id)])


class PostCategory(models.Model):
    post=models.ForeignKey(Post, on_delete=models.CASCADE)
    category=models.ForeignKey(Category, on_delete=models.CASCADE)

class Comment(models.Model):
    text=models.TextField()
    creation_time = models.DateTimeField(auto_now_add=True)
    comment_rating= models.FloatField(default=0.0)
    #--
    post=models.ForeignKey(Post, on_delete=models.CASCADE)
    user=models.ForeignKey(User,on_delete=models.CASCADE)

    def like(self):
        self.comment_rating+=1
        self.save()
    def dislike(self):
        self.comment_rating-=1
        self.save()
