from django.urls import path
from . import views

app_name = 'posts'

urlpatterns = [
    path('posts/', views.PostsListView.as_view(), name='posts_list'),
    path('posts/<int:pk>', views.PostDetailView.as_view(), name='post_detail'),
    path('posts/<int:pk>/like/', views.like_post, name='like_post'),
    path('posts/<int:pk>/dislike/', views.dislike_post, name='dislike_post'),
    path('posts/create', views.CreatePostView.as_view(), name="create_post"),
    path('posts/<int:pk>/update', views.UpdatePostView.as_view(), name="update_post"),
    path('posts/<int:post_id>/comment', views.leave_comment_view, name='post_comment'),
    path('posts/<int:pk>/delete', views.DeletePostView.as_view(), name="delete_post"),
]
