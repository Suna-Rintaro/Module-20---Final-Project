from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import (ListView, DetailView, CreateView,UpdateView,DeleteView)
from .models import Post
from .filters import PostFilter
from .forms import PostForm
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin

# Create your views here.
class PostsList(ListView):
    model = Post
    ordering = 'creation_time'
    template_name = 'posts.html'
    context_object_name = 'posts'
    paginate_by = 10

class PostDetail(DetailView):
    model = Post
    template_name = 'post.html'
    context_object_name = 'post'
    pk_url_kwarg = 'id'

class SearchNews(ListView):
    model = Post
    ordering = '-creation_time'
    template_name = 'posts_filter.html'
    context_object_name = 'posts'
    paginate_by = 10

    def get_queryset(self):
        queryset = super().get_queryset()
        self.filterset = PostFilter(self.request.GET, queryset)
        return self.filterset.qs

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['filterset'] = self.filterset
        return context

class PostCreate(PermissionRequiredMixin,CreateView):
    permission_required = ('news_portal_app.add_post',)
    form_class = PostForm
    model = Post
    template_name = 'post_edit.html'

    def form_valid(self, form):
        post = form.save(commit=False)
        # Устанавливаем тип поста, который был передан в URL
        post.article_or_news = self.post_type
        return super().form_valid(form)
class NewsCreate(PostCreate):
    post_type = 'news'
class ArticleCreate(PostCreate):
    post_type = 'article'


class PostUpdate(LoginRequiredMixin,PermissionRequiredMixin,UpdateView):
    permission_required = ('news_portal_app.change_post',)
    form_class = PostForm
    model = Post
    template_name = 'post_edit.html'
class NewsUpdate(PostUpdate):
    def get_queryset(self):
        return Post.objects.filter(article_or_news='news')
class ArticleUpdate(PostUpdate):
    def get_queryset(self):
        return Post.objects.filter(article_or_news='article')

class PostDelete(DeleteView):
    model = Post
    template_name = 'post_delete.html'
    success_url = reverse_lazy('post_list')









