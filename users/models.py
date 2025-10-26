from django.db import models
from django.contrib.auth.models import AbstractUser
from datetime import datetime
import os

def convert_user_avatar_name(instance, filename):
    ext = filename.split('.')[-1]
    filename = '{:%Y-%m-%d-%H-%M-%S-%f}.{}'.format(datetime.now(), ext)
    return os.path.join('users/avatars/', filename)

# На самом деле в Django уже есть таблица (модель) для "users"
# Но для приличия создал модель наследуя все от готового класса
class UsersModel(AbstractUser):
    avatar = models.ImageField(upload_to=convert_user_avatar_name, null=True, blank=True)

    def get_full_username(self):
        return f"{self.username} - {self.get_full_name()}"

    def __str__(self):
        return self.username

    class Meta:
        verbose_name = 'Пользователь'
        verbose_name_plural = 'Пользователи'
