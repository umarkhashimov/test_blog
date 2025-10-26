from django.shortcuts import render
from django.views.generic import TemplateView
from posts.models import PostsModel

class HomeView(TemplateView):
    template_name = 'home.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        user = self.request.user
        if user and user.is_authenticated:
            context['obj'] = user

            posts = PostsModel.objects.filter(user=user)
            context['posts_count'] = posts.count()

            likes_total = sum(post.likes.count() for post in posts)
            context['likes_count'] = likes_total

            dislikes_total = sum(post.dislikes.count() for post in posts)
            context['dislikes_count'] = dislikes_total

            views_total = sum(post.views for post in posts)
            context['views_count'] = views_total

        return context