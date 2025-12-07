from django.contrib import admin

# Register your models here.
from .models import Category, LearningCenter
admin.site.register(Category)
admin.site.register(LearningCenter)