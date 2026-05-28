from django.urls import path
from .views import (
    PostsList, PostDetail, SearchNews, NewsCreate, ArticleCreate,
    NewsUpdate, ArticleUpdate, PostDelete)

urlpatterns = [
    path('', PostsList.as_view(), name='post_list'),
    path('<int:id>', PostDetail.as_view(), name='post_detail'),
    path('search/', SearchNews.as_view(), name='post_search'),
    path('news/create/', NewsCreate.as_view(), name='news_create'),
    path('articles/create/', ArticleCreate.as_view(), name='articles_create'),
    path('news/<int:pk>/edit/', NewsUpdate.as_view(), name='news_update'),
    path('articles/<int:pk>/edit/', ArticleUpdate.as_view(), name='articles_update'),
    path('news/<int:pk>/delete/', PostDelete.as_view(), name='news_delete'),
    path('articles/<int:pk>/delete/', PostDelete.as_view(), name='article_delete'),
]
