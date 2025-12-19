from django.contrib import admin

from .models import Category, Lesson

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display=['name']

@admin.register(Lesson)
class LessonAdmin(admin.ModelAdmin):
    list_display=['category', 'title']