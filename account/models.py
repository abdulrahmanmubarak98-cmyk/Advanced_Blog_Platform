from django.db import models
from django.contrib.auth.models import User


class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    other_name = models.CharField(max_length=50, blank=True)
    bio = models.TextField(max_length=250, blank=True)
    profile_picture = models.ImageField(upload_to="profiles/", blank=True, null=True)
    location = models.CharField(max_length=30, blank=True)
    website = models.URLField(blank=True)

    def __str__(self):
        return self.user.username
