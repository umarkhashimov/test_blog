from django.db import models
from tinymce.models import HTMLField
from users.models import UsersModel


class PostsModel(models.Model):
    user = models.ForeignKey(UsersModel, on_delete=models.SET_NULL, null=True)
    title = models.CharField(max_length=300, verbose_name="Название")
    content = HTMLField(verbose_name="Контент")
    likes = models.ManyToManyField(UsersModel, related_name='liked_posts', blank=True)
    dislikes = models.ManyToManyField(UsersModel, related_name='disliked_posts', blank=True)
    views = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.id}. {self.title}"
    
    class Meta:
        verbose_name = 'пост'
        verbose_name_plural = 'посты'
        ordering = ['-id']


class PostCommentsModel(models.Model):
    user = models.ForeignKey(UsersModel, on_delete=models.CASCADE)
    post = models.ForeignKey(PostsModel, on_delete=models.CASCADE)
    message = models.TextField(max_length=500)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'коментария'
        verbose_name_plural = 'коментарии'
        ordering = ['-id']