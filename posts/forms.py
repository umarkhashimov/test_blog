from django import forms

from .models import PostsModel
from tinymce.widgets import TinyMCE

class CreatePostForm(forms.ModelForm):
    content = forms.CharField(widget=TinyMCE(), label="Контент")
    
    class Meta:
        model = PostsModel
        exclude = ['user', 'likes', 'dislikes', 'views']