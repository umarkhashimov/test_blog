from django.contrib import admin
from .models import PostsModel, PostCommentsModel

@admin.register(PostsModel)
class PostsModelAdmin(admin.ModelAdmin):
    list_display = ['id', 'user', 'created_at', 'updated_at']


@admin.register(PostCommentsModel)
class PostCommentsModelAdmin(admin.ModelAdmin):
    list_display = ['id', 'user', 'created_at', 'updated_at']
