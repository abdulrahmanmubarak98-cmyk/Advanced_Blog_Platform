from django.contrib import admin

from blog.models import Post, Category, Tag

admin.site.register([Post, Category, Tag])
