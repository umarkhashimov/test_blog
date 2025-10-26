from django.shortcuts import render, get_object_or_404, redirect
from django.core.exceptions import PermissionDenied
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from .models import PostsModel, PostCommentsModel
from django.contrib.auth.decorators import login_required
from .forms import CreatePostForm
from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin

class PostsListView(ListView):
    template_name = 'posts.html'
    context_object_name = 'posts'
    model = PostsModel
    paginate_by = 20

    def get_queryset(self):
        queryset =  super().get_queryset()
        q = self.request.GET.get('q')

        if q:
            queryset = queryset.filter(title__icontains=q)

        return queryset

class PostDetailView(DetailView):
    model = PostsModel
    template_name = 'post_detail.html'
    context_object_name = 'post'

    def get_object(self, queryset=None):
        post = super().get_object(queryset)

        session_key = f'viewed_post_{post.pk}'

        if self.request.user != post.user and not self.request.session.get(session_key, False):
            post.views += 1
            post.save(update_fields=['views'])
            self.request.session[session_key] = True

        return post

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['comments'] = PostCommentsModel.objects.filter(post=self.get_object())
        return context

class CreatePostView(LoginRequiredMixin, CreateView):
    model = PostsModel
    form_class = CreatePostForm
    template_name = 'post_create.html'
    login_url = 'users:login'

    def get_success_url(self):
        messages.success(self.request, "Пост упешно создан !")
        return reverse_lazy('posts:posts_list')

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)
    
class UpdatePostView(LoginRequiredMixin, UpdateView):
    model = PostsModel
    form_class = CreatePostForm
    template_name = 'post_create.html'
    login_url = 'users:login'
    success_url = reverse_lazy('posts:posts_list')

    def get_success_url(self):
        messages.success(self.request, "Пост успешно изменен!")
        return super().get_success_url()

    def dispatch(self, request, *args, **kwargs):
        post = self.get_object()
        if post.user != request.user:
            return redirect('posts:post_detail', pk=post.id)  
        return super().dispatch(request, *args, **kwargs)

def like_post(request, pk):
    if request.user.is_authenticated:

        post = get_object_or_404(PostsModel, pk=pk)
        user = request.user

        if user in post.likes.all():
            post.likes.remove(user)
        else:
            post.likes.add(user)
            post.dislikes.remove(user)  

    return redirect('posts:post_detail', pk=pk)


def dislike_post(request, pk):
    if request.user.is_authenticated:
        post = get_object_or_404(PostsModel, pk=pk)
        user = request.user

        if user in post.dislikes.all():
            post.dislikes.remove(user)
        else:
            post.dislikes.add(user)
            post.likes.remove(user)

    return redirect('posts:post_detail', pk=pk)

def leave_comment_view(request, post_id):
    post = get_object_or_404(PostsModel, pk=post_id)

    if request.method == 'POST':
        message = request.POST.get('message')

        try:
            comment = PostCommentsModel.objects.create(
                user=request.user,
                post=post,
                message=message
            )
        
        except Exception as e:
            messages.error(request, f"Произошла ошибка {e}")
    
    return redirect('posts:post_detail', pk=post.id)

class DeletePostView(LoginRequiredMixin, DeleteView):
    model = PostsModel
    login_url = 'users:login'
    success_url = reverse_lazy('posts:posts_list')

    def dispatch(self, request, *args, **kwargs):
        post = self.get_object()
        if post.user != request.user:
            raise PermissionDenied
        return super().dispatch(request, *args, **kwargs)

    def get(self, request, *args, **kwargs):
        return self.post(request, *args, **kwargs)

    def post(self, request, *args, **kwargs):
        messages.success(request, "Пост успешно удалён!")
        self.get_object().delete()
        return redirect(self.success_url)