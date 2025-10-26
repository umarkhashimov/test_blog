from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.views import PasswordChangeView
from django.contrib.messages.views import SuccessMessageMixin
from django.urls import reverse_lazy
from django.contrib import messages
from .forms import LoginForm, RegisterForm, ProfileUpdateForm
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import UpdateView, DetailView
from .models import UsersModel
from posts.models import PostsModel

def login_view(request):
    if request.user.is_authenticated:
        return redirect('main:home')

    form = LoginForm(request, data=request.POST or None)

    if request.method == 'POST':
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f'Добро пожаловать, {user.username}!')
            return redirect('main:home')
        else:
            messages.error(request, 'Неверное имя или пароль.')

    return render(request, 'login.html', {'form': form})


def register_view(request):
    if request.user.is_authenticated:
        return redirect('main:home')

    form = RegisterForm(request.POST or None, request.FILES or None)

    if request.method == 'POST':
        if form.is_valid():
            user = form.save()
            messages.success(request, f'Аккаунт создан успешно, {user.username}')
            return redirect('users:login')
        else:
            messages.error(request, 'Пожалуйста исправьте ошибки ниже.')

    return render(request, 'register.html', {'form': form})

class CustomPasswordChangeView(SuccessMessageMixin, PasswordChangeView):
    template_name = 'update_password.html'
    success_url = reverse_lazy('users:profile_update')
    success_message = "Пароль успешно обновлен!"


class ProfileUpdateView(LoginRequiredMixin, UpdateView):
    model = UsersModel
    form_class = ProfileUpdateForm
    template_name = 'profile.html'
    success_url = reverse_lazy('main:home')
    login_url = 'users:login'

    def get_object(self, queryset=None):
        return self.request.user

    def form_valid(self, form):
        messages.success(self.request, "Ваш профиль успешно обновлён!")
        return super().form_valid(form)
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['obj'] = self.get_object()
        posts = PostsModel.objects.filter(user=self.get_object())
        context['posts_count'] = posts.count()

        likes_total = sum(post.likes.count() for post in posts)
        context['likes_count'] = likes_total

        dislikes_total = sum(post.dislikes.count() for post in posts)
        context['dislikes_count'] = dislikes_total

        views_total = sum(post.views for post in posts)
        context['views_count'] = views_total
        return context
    
class ProfileInfoView(DetailView):
    model = UsersModel
    template_name = 'profile_info.html'
    context_object_name = 'obj'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        posts = PostsModel.objects.filter(user=self.get_object())
        context['posts_count'] = posts.count()

        likes_total = sum(post.likes.count() for post in posts)
        context['likes_count'] = likes_total

        dislikes_total = sum(post.dislikes.count() for post in posts)
        context['dislikes_count'] = dislikes_total

        views_total = sum(post.views for post in posts)
        context['views_count'] = views_total
        return context