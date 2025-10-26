from django.urls import path
from django.contrib.auth.views import LogoutView
from . import views

app_name = 'users'


urlpatterns = [
    path('login/', views.login_view, name='login'),
    path('logout/', LogoutView.as_view(next_page='/'), name='logout'),
    path('register/', views.register_view, name="register"),
    path('profile/', views.ProfileUpdateView.as_view(), name="profile_update"),
    path('profile/update-password', views.CustomPasswordChangeView.as_view(), name="update_password"),
    path('user/<int:pk>/info', views.ProfileInfoView.as_view(), name='profile-info')

]