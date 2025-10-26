from django.contrib import admin

from .models import UsersModel

@admin.register(UsersModel)
class UsersModelAdmin(admin.ModelAdmin):
    list_display = ['id', 'username', 'first_name', 'last_name']
    list_display_links = ['id', 'username']
    search_fields = ['username', 'first_name', 'last_name']