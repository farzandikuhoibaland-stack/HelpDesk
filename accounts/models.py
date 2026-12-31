from django.db import models
from django.contrib.auth.models import AbstractUser
from django.conf import settings

class User(AbstractUser):
    email = models.EmailField(unique = True)
    phone = models.CharField(max_length = 13, blank = True)
    avatar = models.ImageField(upload_to='avatars/', blank = True)
    company = models.CharField(max_length = 100, blank = True)

    
class EmailCode(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete = models.CASCADE, related_nmae = 'codes')
    code = models.CharField(max_length = 6)
    created_at = models.DateTimeField(auto_now_add = True)


    def __str__(self) -> str:
        return f'{self.user}: {self.code}'

